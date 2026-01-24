from bottle import Bottle, request, response, run
from peewee import *
import json

app = Bottle()

# ==========================
# DATABASES
# ==========================
dbB = SqliteDatabase('DB-B.db')              # karena DB‑B ada di folder SiteB
dbA = SqliteDatabase('../SiteA/DB-A.db')    # akses DB‑A di SiteA

class CarsB(Model):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()
    description = TextField()
    class Meta:
        database = dbB

class CarsA(Model):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()
    description = TextField()
    class Meta:
        database = dbA

dbB.connect()
dbB.create_tables([CarsB])

dbA.connect()
dbA.create_tables([CarsA])

# ==========================
# ROOT
# ==========================
@app.get('/')
def masukkeindeks():
    return "MS3 Server Ready"

# ==========================
# READ (DB-B only)
# ==========================
@app.get('/cars')
def read_cars():
    datas = []
    for row in CarsB.select():
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description,
            'source': 'DB-B'
        })
    response.content_type = 'application/json'
    return json.dumps(datas)

# ==========================
# CREATE (DB-B + DB-A)
# ==========================
@app.post('/cars/')
def create_car():
    data = request.json

    # Simpan ke DB-B
    CarsB.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    # Simpan ke DB-A
    CarsA.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    response.content_type = 'application/json'
    return json.dumps({"message": "Car saved to DB-B and DB-A"})

# ==========================
# UPDATE (DB-B + DB-A)
# ==========================
@app.put('/cars/update')
def update_car():
    data = request.json
    car_id = data.get("id")

    # Update DB-B
    CarsB.update(
        carname=data.get("carname"),
        carbrand=data.get("carbrand"),
        carmodel=data.get("carmodel"),
        carprice=data.get("carprice"),
        description=data.get("description")
    ).where(CarsB.id == car_id).execute()

    # Update DB-A
    CarsA.update(
        carname=data.get("carname"),
        carbrand=data.get("carbrand"),
        carmodel=data.get("carmodel"),
        carprice=data.get("carprice"),
        description=data.get("description")
    ).where(CarsA.id == car_id).execute()

    response.content_type = 'application/json'
    return json.dumps({"message": "Car updated in DB-B and DB-A"})

# ==========================
# DELETE (DB-B + DB-A)
# ==========================
@app.delete('/cars/delete')
def delete_car():
    data = request.json
    car_id = data.get("id")

    # Hapus dari DB-B
    CarsB.delete().where(CarsB.id == car_id).execute()

    # Hapus dari DB-A
    CarsA.delete().where(CarsA.id == car_id).execute()

    response.content_type = 'application/json'
    return json.dumps({"message": "Car deleted from DB-B and DB-A"})

# ==========================
# SEARCH (DB-B + DB-A)
# ==========================
@app.get('/cars/search')
def search_car():
    keyword = request.query.q or ""
    datas = []

    # Cari di DB-B
    for row in CarsB.select().where(CarsB.carname.contains(keyword)):
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description,
            'source': 'DB-B'
        })

    # Cari di DB-A
    for row in CarsA.select().where(CarsA.carname.contains(keyword)):
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description,
            'source': 'DB-A'
        })

    response.content_type = 'application/json'
    return json.dumps(datas)

# ==========================
# RUN SERVER
# ==========================
if __name__ == '__main__':
    run(app, host='localhost', port=5053, debug=True)