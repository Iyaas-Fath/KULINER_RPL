import os
import mysql.connector


def _load_env_file():
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val


_load_env_file()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "kuliner_nusantara"),
    )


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
                    "spicy": int(r.get("spicy_score") or 2),
                    "sweet": int(r.get("sweet_score") or 1),
                    "savory": int(r.get("savory_score") or 4),
                    "rich": int(r.get("rich_score") or 3),
                    "fresh": int(r.get("fresh_score") or 2),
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