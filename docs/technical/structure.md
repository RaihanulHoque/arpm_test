# Project Structure

```
app/
  Http/Controllers/   Controller.php (base), OrderController.php, NewOrderController.php (WIP, see Current State)
  Models/              User.php only
  Providers/           AppServiceProvider.php
routes/
  web.php              default welcome route only
  console.php
database/
  migrations/          default users/cache/jobs tables only
resources/views/
  welcome.blade.php    only view present
tests/
  Feature/, Unit/      default ExampleTest only
docs/                  this documentation site (MkDocs + Material)
```
