from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host="db",
        database="assetdb",
        user="admin",
        password="admin123"
    )

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS assets (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            category VARCHAR(100) NOT NULL
        );
    """)

    conn.commit()
    cur.close()
    conn.close()

create_table()


@app.route("/")
def home():
    return jsonify({"message": "IT Asset Management API is running!"})


@app.route("/assets", methods=["GET"])
def get_assets():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name, category FROM assets ORDER BY id;")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    assets = []

    for row in rows:
        assets.append({
            "id": row[0],
            "name": row[1],
            "category": row[2]
        })

    return jsonify(assets)


@app.route("/assets", methods=["POST"])
def create_asset():

    data = request.get_json()

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO assets(name, category)
        VALUES (%s, %s)
        RETURNING id;
        """,
        (
            data["name"],
            data["category"]
        )
    )

    asset_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({
        "message": "Asset created successfully",
        "id": asset_id
    }), 201


@app.route("/assets/<int:id>", methods=["DELETE"])
def delete_asset(id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM assets WHERE id=%s RETURNING id;",
        (id,)
    )

    deleted = cur.fetchone()

    conn.commit()
    cur.close()
    conn.close()

    if deleted:
        return jsonify({"message": "Asset deleted"})
    else:
        return jsonify({"message": "Asset not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
