from bottle import Bottle, request, response, run
from peewee import *
import json

app = Bottle()

# ==========================
# DATABASES
# ==========================
dbB = SqliteDatabase('DB-B.db')
dbA = SqliteDatabase('DB-A.db')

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
# READ (DB-B)
# ==========================
@app.get('/cars')
def read_cars():
    rows = CarsB.select()
    datas = []

    for row in rows:
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description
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

    return {"message": "Car saved to DB-B and DB-A"}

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

    # Update DB-A (jika ada)
    try:
        CarsA.update(
            carname=data.get("carname"),
            carbrand=data.get("carbrand"),
            carmodel=data.get("carmodel"),
            carprice=data.get("carprice"),
            description=data.get("description")
        ).where(CarsA.id == car_id).execute()
    except:
        pass

    return {"message": "Car updated in DB-B and DB-A"}

# ==========================
# DELETE (DB-B + DB-A)
# ==========================
@app.delete('/cars/delete')
def delete_car():
    data = request.json
    car_id = data.get("id")

    # Hapus dari DB-B
    CarsB.delete().where(CarsB.id == car_id).execute()

    # Hapus dari DB-A (jika ada)
    try:
        CarsA.delete().where(CarsA.id == car_id).execute()
    except:
        pass

    return {"message": "Car deleted from DB-B and DB-A"}

# ==========================
# SEARCH (DB-B)
# ==========================
@app.get('/cars/search')
def search_car():
    keyword = request.query.q or ""
    rows = CarsB.select().where(CarsB.carname.contains(keyword))

    datas = []
    for row in rows:
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description
        })

    response.content_type = 'application/json'
    return json.dumps(datas)

# ==========================
# RUN SERVER
# ==========================
if __name__ == '__main__':
    run(app, host='localhost', port=5053, debug=True)