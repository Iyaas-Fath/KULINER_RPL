import os

from env_loader import load_dotenv


load_dotenv()
 

def get_connection():
    # Diimpor di sini agar aplikasi tetap jalan (pakai data.py) tanpa paket MySQL.
    import mysql.connector

    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "kuliner_nusantara"),
    )


def _score(row: dict, column: str, default: int) -> int:
    value = row.get(column)
    return default if value is None else int(value)


def load_dishes_from_db(include_optional: bool = True) -> list[dict]:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    sql = "SELECT * FROM dishes"
    if not include_optional:
        sql += " WHERE is_optional = 0"
    sql += " ORDER BY is_popular DESC, id ASC"

    cursor.execute(sql)
    rows = cursor.fetchall()

    dishes = []
    for r in rows:
        dish_id = r["id"]

        cursor.execute(
            "SELECT component_key, name_id, name_en, role_id, role_en "
            "FROM dish_components WHERE dish_id = %s ORDER BY sort_order ASC",
            (dish_id,),
        )
        comps = cursor.fetchall()

        cursor.execute(
            "SELECT tag_type, tag_value FROM dish_tags WHERE dish_id = %s",
            (dish_id,),
        )
        tags = cursor.fetchall()

        raw_dietary = r.get("dietary_tags") or ""
        dietary_list = [t.strip() for t in str(raw_dietary).split(",") if t.strip()]

        dishes.append(
            {
                "slug": r["slug"],
                "category": (r["category_id"], r["category_en"]),
                "name": (r["name_id"], r["name_en"]),
                "region": (r["region_id"], r["region_en"]),
                "spice_level": (r["spice_level_id"], r["spice_level_en"]),
                "flavor_profile": (r["flavor_profile_id"], r["flavor_profile_en"]),
                "flavor_pairing": (r["flavor_pairing_id"], r["flavor_pairing_en"]),
                "story": (r["story_id"], r["story_en"]),
                "popular": bool(r["is_popular"]),
                "optional": bool(r["is_optional"]),
                "scores": {
                    "spicy": _score(r, "spicy_score", 2),
                    "sweet": _score(r, "sweet_score", 1),
                    "savory": _score(r, "savory_score", 4),
                    "rich": _score(r, "rich_score", 3),
                    "fresh": _score(r, "fresh_score", 2),
                },
                "dietary_tags": dietary_list,
                "parts": [
                    ((c["name_id"], c["name_en"]), (c["role_id"], c["role_en"]))
                    for c in comps
                ],
                "ingredients": [t["tag_value"] for t in tags if t["tag_type"] == "ingredient"],
                "tags": [t["tag_value"] for t in tags],
            }
        )

    cursor.close()
    conn.close()
    return dishes