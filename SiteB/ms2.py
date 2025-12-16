from bottle import Bottle, request, response, run
from peewee import *
import json

app = Bottle()

# ==========================
# DATABASES
# ==========================
dbA = SqliteDatabase('DB-A.db')
dbB = SqliteDatabase('DB-B.db')

class CarsA(Model):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()
    description = TextField()
    class Meta:
        database = dbA

class CarsB(Model):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()
    description = TextField()
    class Meta:
        database = dbB

dbA.connect()
dbA.create_tables([CarsA])

dbB.connect()
dbB.create_tables([CarsB])

# ==========================
# ROOT
# ==========================
@app.get('/')
def masukkeindeks():
    return "MS2 Server Ready"

# ==========================
# READ (DB-A)
# ==========================
@app.get('/cars')
def read_cars():
    rows = CarsA.select()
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
# CREATE (DB-A + DB-B)
# ==========================
@app.post('/cars/')
def create_car():
    data = request.json

    # Simpan ke DB-A
    CarsA.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    # Simpan ke DB-B
    CarsB.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    return {"message": "Car saved to DB-A and DB-B"}

# ==========================
# UPDATE (DB-A + DB-B)
# ==========================
@app.put('/cars/update')
def update_car():
    data = request.json
    car_id = data.get("id")

    # Update DB-A
    CarsA.update(
        carname=data.get("carname"),
        carbrand=data.get("carbrand"),
        carmodel=data.get("carmodel"),
        carprice=data.get("carprice"),
        description=data.get("description")
    ).where(CarsA.id == car_id).execute()

    # Update DB-B (jika ada)
    try:
        CarsB.update(
            carname=data.get("carname"),
            carbrand=data.get("carbrand"),
            carmodel=data.get("carmodel"),
            carprice=data.get("carprice"),
            description=data.get("description")
        ).where(CarsB.id == car_id).execute()
    except:
        pass

    return {"message": "Car updated in DB-A and DB-B"}

# ==========================
# DELETE (DB-A + DB-B)
# ==========================
@app.delete('/cars/delete')
def delete_car():
    data = request.json
    car_id = data.get("id")

    # Hapus dari DB-A
    CarsA.delete().where(CarsA.id == car_id).execute()

    # Hapus dari DB-B (jika ada)
    try:
        CarsB.delete().where(CarsB.id == car_id).execute()
    except:
        pass

    return {"message": "Car deleted from DB-A and DB-B"}

# ==========================
# SEARCH (DB-A)
# ==========================
@app.get('/cars/search')
def search_car():
    keyword = request.query.q or ""
    rows = CarsA.select().where(CarsA.carname.contains(keyword))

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
    run(app, host='localhost', port=5052, debug=True)