from bottle import Bottle, request, template, redirect
import requests
import json

app = Bottle()

# ==========================
# INDEX
# ==========================
@app.get('/')
def masukkeindeks():
    # Ambil data dari masing-masing microservice
    datas_ms1 = requests.get("http://localhost:5051/cars").json()
    datas_ms2 = requests.get("http://localhost:5052/cars").json()
    datas_ms3 = requests.get("http://localhost:5053/cars").json()

    # Gabungkan data DB-A: dari MS1, MS2, MS3 yang source-nya DB-A
    rows_dba = []
    for row in datas_ms1:
        rows_dba.append(row)
    for row in datas_ms2:
        if row.get('source') == 'DB-A':
            rows_dba.append(row)
    for row in datas_ms3:
        if row.get('source') == 'DB-A':
            rows_dba.append(row)

    # Gabungkan data DB-B: dari MS2, MS3 yang source-nya DB-B
    rows_dbb = []
    for row in datas_ms2:
        if row.get('source') == 'DB-B':
            rows_dbb.append(row)
    for row in datas_ms3:
        if row.get('source') == 'DB-B':
            rows_dbb.append(row)

    return template('index', rows_dba=rows_dba, rows_dbb=rows_dbb)

# ==========================
# MICRO SERVICE LIST
# ==========================
@app.get('/ms1')
def ms1():
    datas = requests.get("http://localhost:5051/cars")
    rows = json.loads(datas.text)
    return template('indexms', rows=rows, servermana='MS1', DB='DB-A')

@app.get('/ms2')
def ms2():
    datas = requests.get("http://localhost:5052/cars")
    rows = json.loads(datas.text)
    return template('indexms', rows=rows, servermana='MS2', DB='DB-A+DB-B')

@app.get('/ms3')
def ms3():
    datas = requests.get("http://localhost:5053/cars")
    rows = json.loads(datas.text)
    return template('indexms', rows=rows, servermana='MS3', DB='DB-B+DB-A')

# ==========================
# CREATE
# ==========================
@app.get('/createcar/<ms>')
def createcar(ms):
    return template('createcar', servermana=ms)

@app.post('/createcarsave_ms1')
def createcarsave_ms1():
    datacar = {
        "carname": request.forms.get('carName'),
        "carbrand": request.forms.get('carBrand'),
        "carmodel": request.forms.get('carModel'),
        "carprice": request.forms.get('carPrice'),
        "description": "input from appx to MS1"
    }
    requests.post("http://localhost:5051/cars/", json=datacar)
    return redirect('/ms1')

@app.post('/createcarsave_ms2')
def createcarsave_ms2():
    datacar = {
        "carname": request.forms.get('carName'),
        "carbrand": request.forms.get('carBrand'),
        "carmodel": request.forms.get('carModel'),
        "carprice": request.forms.get('carPrice'),
        "description": "input from appx to MS2"
    }
    requests.post("http://localhost:5052/cars/", json=datacar)
    return redirect('/ms2')

@app.post('/createcarsave_ms3')
def createcarsave_ms3():
    datacar = {
        "carname": request.forms.get('carName'),
        "carbrand": request.forms.get('carBrand'),
        "carmodel": request.forms.get('carModel'),
        "carprice": request.forms.get('carPrice'),
        "description": "input from appx to MS3"
    }
    requests.post("http://localhost:5053/cars/", json=datacar)
    return redirect('/ms3')

# ==========================
# READ
# ==========================
@app.get('/readcar/<ms>')
def readcar(ms):
    if ms == 'MS1':
        datas = requests.get("http://localhost:5051/cars")
        rows = json.loads(datas.text)
        return template('readcar', rows=rows, servermana=ms, DB='DB-A')

    elif ms == 'MS2':
        datas = requests.get("http://localhost:5052/cars")
        rows = json.loads(datas.text)
        return template('readcar', rows=rows, servermana=ms, DB='DB-A+DB-B')

    elif ms == 'MS3':
        datas = requests.get("http://localhost:5053/cars")
        rows = json.loads(datas.text)
        return template('readcar', rows=rows, servermana=ms, DB='DB-B+DB-A')

# ==========================
# UPDATE
# ==========================
@app.get('/updatecar/<ms>')
def updatecar(ms):
    return template('updatecar', servermana=ms)

@app.post('/updatecarsave')
def updatecarsave():
    servermana = request.forms.get('servermana')

    payload = {
        "id": request.forms.get('carId'),
        "carname": request.forms.get('carName'),
        "carbrand": request.forms.get('carBrand'),
        "carmodel": request.forms.get('carModel'),
        "carprice": request.forms.get('carPrice'),
        "description": request.forms.get('description')
    }

    if servermana == 'MS1':
        requests.put("http://localhost:5051/cars/update", json=payload)
        return redirect('/ms1')

    elif servermana == 'MS2':
        requests.put("http://localhost:5052/cars/update", json=payload)
        return redirect('/ms2')

    elif servermana == 'MS3':
        requests.put("http://localhost:5053/cars/update", json=payload)
        return redirect('/ms3')

# ==========================
# DELETE
# ==========================
@app.get('/deletecar/<ms>')
def deletecar(ms):
    return template('deletecar', servermana=ms)

@app.post('/deletecarsave')
def deletecarsave():
    servermana = request.forms.get('servermana')
    payload = {"id": request.forms.get('carId')}

    if servermana == 'MS1':
        requests.delete("http://localhost:5051/cars/delete", json=payload)
        return redirect('/ms1')

    elif servermana == 'MS2':
        requests.delete("http://localhost:5052/cars/delete", json=payload)
        return redirect('/ms2')

    elif servermana == 'MS3':
        requests.delete("http://localhost:5053/cars/delete", json=payload)
        return redirect('/ms3')

# ==========================
# SEARCH
# ==========================
@app.get('/searchcar/<ms>')
def searchcar(ms):
    return template('searchcar', datas=None, servermana=ms)

@app.get('/searchcarsave')
def searchcarsave():
    keyword = request.query.keyword or ""
    servermana = request.query.servermana

    if servermana == 'MS1':
        url = f"http://localhost:5051/cars/search?q={keyword}"
    elif servermana == 'MS2':
        url = f"http://localhost:5052/cars/search?q={keyword}"
    elif servermana == 'MS3':
        url = f"http://localhost:5053/cars/search?q={keyword}"
    else:
        servermana = 'MS1'
        url = f"http://localhost:5051/cars/search?q={keyword}"

    datas = requests.get(url).json()
    return template('searchcar', datas=datas, servermana=servermana)

# ==========================
# RUN
# ==========================
if __name__ == '__main__':
    from bottle import run
    run(app, host='localhost', port=5000, debug=True)