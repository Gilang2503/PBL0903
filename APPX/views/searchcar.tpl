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

            <h4>Search Car Data</h4>

            <form method="GET" action="/searchcarsave" style="max-width:400px;">
                <input type="hidden" name="servermana" value="{{ servermana }}">

                <div class="mb-3">
                    <label>Keyword :</label>
                    <input type="text" name="keyword" class="form-control" placeholder="Cari nama mobil...">
                </div>

                <button type="submit" class="btn btn-primary">Search</button>
            </form>

            % if datas:
            <h5 class="mt-4">Hasil Pencarian:</h5>
            <ul class="list-group">
                % for row in datas:
                <li class="list-group-item">
                    <strong>{{ row['carname'] }}</strong><br>
                    Brand: {{ row['carbrand'] }}<br>
                    Model: {{ row['carmodel'] }}<br>
                    Harga: ${{ row['carprice'] }}<br>
                    Deskripsi: {{ row['description'] }}
                </li>
                % end
            </ul>
            % end

        </div>
    </div>

</div>

<script src="/static/js/jquery.min.js"></script>
<script src="/static/js/bootstrap.min.js"></script>

</body>
</html>