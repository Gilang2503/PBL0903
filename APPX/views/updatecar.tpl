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

    <div class="row mt-3">
        <div class="col-md-6">

            <h4>Update Car Data</h4>

            <form method="POST" action="/updatecarsave" style="max-width:400px;">
                <input type="hidden" name="servermana" value="{{ servermana }}">

                <div class="mb-3">
                    <label>ID Mobil :</label>
                    <input type="number" name="carId" class="form-control" required>
                </div>

                <div class="mb-3">
                    <label>Nama Mobil :</label>
                    <input type="text" name="carName" class="form-control" required>
                </div>

                <div class="mb-3">
                    <label>Brand Mobil :</label>
                    <input type="text" name="carBrand" class="form-control" required>
                </div>

                <div class="mb-3">
                    <label>Model Mobil :</label>
                    <input type="text" name="carModel" class="form-control" required>
                </div>

                <div class="mb-3">
                    <label>Harga Mobil :</label>
                    <input type="text" name="carPrice" class="form-control" required>
                </div>

                <div class="mb-3">
                    <label>Deskripsi :</label>
                    <input type="text" name="description" class="form-control" required>
                </div>

                <button type="submit" class="btn btn-warning">Update Car</button>
            </form>

        </div>
    </div>

</div>

<script src="/static/js/jquery.min.js"></script>
<script src="/static/js/bootstrap.min.js"></script>

</body>
</html>