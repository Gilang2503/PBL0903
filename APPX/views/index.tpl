<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Microservice | Car Project</title>

  <link href="/static/css/bootstrap.min.css" rel="stylesheet">
  <link href="/static/css/style.css" rel="stylesheet">

  <style>
    .section-box {
      border: 1px solid #ccc;
      padding: 20px;
      margin-bottom: 30px;
      border-radius: 8px;
      background-color: #f9f9f9;
    }
    th, td {
      padding: 10px 15px;
      vertical-align: middle;
      text-align: left;
    }
  </style>
</head>

<body>
<div class="container-fluid">

  <div class="row">
    <div class="col-md-12 text-center">
      <h1>Microservice | Car Project</h1>
      <h3>Pilih Server:
        <a href="/ms1">MS1</a> -
        <a href="/ms2">MS2</a> -
        <a href="/ms3">MS3</a>
      </h3>
    </div>
  </div>

  <div class="row section-box">
    <div class="col-md-12">
      <h4>View Car Data DB-A</h4>
      <table class="table table-bordered table-striped">
        <thead>
          <tr>
            <th>ID</th><th>Name</th><th>Brand</th><th>Model</th><th>Price (USD)</th><th>Description</th>
          </tr>
        </thead>
        <tbody>
          % for data in rows_dba:
          <tr>
            <td>{{data['id']}}</td>
            <td>{{data['carname']}}</td>
            <td>{{data['carbrand']}}</td>
            <td>{{data['carmodel']}}</td>
            <td>{{data['carprice']}}</td>
            <td>{{data['description']}}</td>
          </tr>
          % end
        </tbody>
      </table>
    </div>
  </div>

  <div class="row section-box">
    <div class="col-md-12">
      <h4>View Car Data DB-B</h4>
      <table class="table table-bordered table-striped">
        <thead>
          <tr>
            <th>ID</th><th>Name</th><th>Brand</th><th>Model</th><th>Price (USD)</th><th>Description</th>
          </tr>
        </thead>
        <tbody>
          % for data in rows_dbb:
          <tr>
            <td>{{data['id']}}</td>
            <td>{{data['carname']}}</td>
            <td>{{data['carbrand']}}</td>
            <td>{{data['carmodel']}}</td>
            <td>{{data['carprice']}}</td>
            <td>{{data['description']}}</td>
          </tr>
          % end
        </tbody>
      </table>
    </div>
  </div>

</div>

<script src="/static/js/jquery.min.js"></script>
<script src="/static/js/bootstrap.min.js"></script>
</body>
</html>