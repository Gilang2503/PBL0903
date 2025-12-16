from bottle import Bottle, request, response, run
from peewee import *
import json

app = Bottle()

# ==========================
# DATABASE
# ==========================
db = SqliteDatabase('DB-A.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()
    description = TextField()

db.connect()
db.create_tables([TBCarsWeb])

# ==========================
# ROOT
# ==========================
@app.get('/')
def masukkeindeks():
    return "MS1 Server Ready"

# ==========================
# READ ALL (GET)
# ==========================
@app.get('/cars')
def get_cars():
    rows = TBCarsWeb.select()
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
# CREATE (POST)
# ==========================
@app.post('/cars/')
def create_car():
    data = request.json

    TBCarsWeb.create(
        carname=data.get('carname'),
        carbrand=data.get('carbrand'),
        carmodel=data.get('carmodel'),
        carprice=data.get('carprice'),
        description=data.get('description')
    )

    return {"message": "Car created"}

# ==========================
# UPDATE (PUT)
# ==========================
@app.put('/cars/update')
def update_car():
    data = request.json
    car_id = data.get("id")

    TBCarsWeb.update(
        carname=data.get("carname"),
        carbrand=data.get("carbrand"),
        carmodel=data.get("carmodel"),
        carprice=data.get("carprice"),
        description=data.get("description")
    ).where(TBCarsWeb.id == car_id).execute()

    return {"message": "Car updated"}

# ==========================
# DELETE (DELETE)
# ==========================
@app.delete('/cars/delete')
def delete_car():
    data = request.json
    car_id = data.get("id")

    TBCarsWeb.delete().where(TBCarsWeb.id == car_id).execute()

    return {"message": "Car deleted"}

# ==========================
# SEARCH (GET)
# ==========================
@app.get('/cars/search')
def search_car():
    keyword = request.query.q or ""
    rows = TBCarsWeb.select().where(TBCarsWeb.carname.contains(keyword))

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
    run(app, host='localhost', port=5051, debug=True)