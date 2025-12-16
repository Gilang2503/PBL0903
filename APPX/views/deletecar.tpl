<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">

    <title>Microservice | Car Project</title>

    <link href="/static/css/bootstrap.min.css" rel="stylesheet">
    <link href="/static/css/style.css" rel="stylesheet">
</head>

<body>
<div class="container-fluid">

    <h1>Microservice | Car Project</h1>
    <h3>
        Demo:
        <a href="/createcar/{{servermana}}">Create</a> /
        <a href="/readcar/{{servermana}}">Read</a> /
        <a href="/updatecar/{{servermana}}">Update</a> /
        <a href="/deletecar/{{servermana}}">Delete</a> /
        <a href="/searchcar/{{servermana}}">Search</a>
    </h3>

    <h4>Delete Car Data</h4>

    <form method="POST" action="/deletecarsave" style="max-width:400px;">
        <input type="hidden" name="servermana" value="{{ servermana }}">

        <label>ID Mobil :</label>
        <input type="number" name="carId" class="form-control" required>

        <button type="submit" class="btn btn-danger mt-3">Delete Car</button>
    </form>

</div>
</body>
</html>