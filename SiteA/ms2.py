from bottle import Bottle, request, response, run
from peewee import *
import json

app = Bottle()

# ==========================
# DATABASES
# ==========================
dbA = SqliteDatabase('../SiteA/DB-A.db')
dbB = SqliteDatabase('../SiteB/DB-B.db')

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
# READ (DB-A only)
# ==========================
@app.get('/cars')
def read_cars():
    datas = []
    for row in CarsA.select():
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
# CREATE (DB-A + DB-B)
# ==========================
@app.post('/cars/')
def create_car():
    data = request.json

    CarsA.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    CarsB.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    response.content_type = 'application/json'
    return json.dumps({"message": "Car saved to DB-A and DB-B"})

# ==========================
# UPDATE (DB-A + DB-B)
# ==========================
@app.put('/cars/update')
def update_car():
    data = request.json
    car_id = data.get("id")

    CarsA.update(
        carname=data.get("carname"),
        carbrand=data.get("carbrand"),
        carmodel=data.get("carmodel"),
        carprice=data.get("carprice"),
        description=data.get("description")
    ).where(CarsA.id == car_id).execute()

    CarsB.update(
        carname=data.get("carname"),
        carbrand=data.get("carbrand"),
        carmodel=data.get("carmodel"),
        carprice=data.get("carprice"),
        description=data.get("description")
    ).where(CarsB.id == car_id).execute()

    response.content_type = 'application/json'
    return json.dumps({"message": "Car updated in DB-A and DB-B"})

# ==========================
# DELETE (DB-A + DB-B)
# ==========================
@app.delete('/cars/delete')
def delete_car():
    data = request.json
    car_id = data.get("id")

    CarsA.delete().where(CarsA.id == car_id).execute()
    CarsB.delete().where(CarsB.id == car_id).execute()

    response.content_type = 'application/json'
    return json.dumps({"message": "Car deleted from DB-A and DB-B"})

# ==========================
# SEARCH (DB-A + DB-B)
# ==========================
@app.get('/cars/search')
def search_car():
    keyword = request.query.q or ""
    datas = []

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

    response.content_type = 'application/json'
    return json.dumps(datas)

# ==========================
# RUN SERVER
# ==========================
if __name__ == '__main__':
    run(app, host='localhost', port=5052, debug=True)