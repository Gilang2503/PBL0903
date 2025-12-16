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

      <div class="row">
        <div class="col-md-12">
          <h1>Microservice {{servermana}} | Car Project</h1>
          <h3>
            Demo:
            <a href="/createcar/{{servermana}}">Create</a> /
            <a href="/readcar/{{servermana}}">Read</a> /
            <a href="/updatecar/{{servermana}}">Update</a> /
            <a href="/deletecar/{{servermana}}">Delete</a> /
            <a href="/searchcar/{{servermana}}">Search</a>
          </h3>
        </div>
      </div>

      <br>

      <div class="row">
        <div class="col-md-12">
          <h4>Create Car Data {{servermana}}</h4>

          % if servermana == 'MS1':
          <form action="/createcarsave_ms1" method="post">

          % elif servermana == 'MS2':
          <form action="/createcarsave_ms2" method="post">

          % elif servermana == 'MS3':
          <form action="/createcarsave_ms3" method="post">
          % end

            <div class="form-group">
              <label>Name</label>
              <input type="text" class="form-control" name="carName">
            </div>

            <div class="form-group">
              <label>Brand</label>
              <input type="text" class="form-control" name="carBrand">
            </div>

            <div class="form-group">
              <label>Model</label>
              <input type="text" class="form-control" name="carModel">
            </div>

            <div class="form-group">
              <label>Price</label>
              <input type="text" class="form-control" name="carPrice">
            </div>

            <button type="submit" class="btn btn-primary">Submit</button>
          </form>

        </div>
      </div>

    </div>

    <script src="/static/js/jquery.min.js"></script>
    <script src="/static/js/bootstrap.min.js"></script>
  </body>
</html>