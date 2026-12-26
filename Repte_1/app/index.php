<?php
$msg = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST'){
   $user = $_POST['username'] ?? '';
   $pass = $_POST['password'] ?? '';

       if($user === 'admin' && $pass === 'admin'){
           $msg = '<p style="color: green; font-weight: bold;">Flag: AixoHoSapTothom';
       } else {
           $msg = '<p style="color: red;">Usuari o contrasenya incorrectes.</p>';
       }
}
?>
<!DOCTYPE html>
<html lang="ca">
<head>
   <meta charset="UTF-8">
   <title>PTB - Repte 1</title>
</head>
<body>
   <h2>Unauthorized Access Prohibited</h2>
   <h3>Access restricted to admin personnel only</h3>
   <h3>WARNING: All activity on this system is monitored and recorded</h3>

   <?php if ($msg) echo $msg; ?>

   <form method="POST" action="">
      <div>
         <label>User:</label><br>
         <input type="text" name="username" required>
      </div>
      <br>
      <div>
         <label>Password:</label><br>
         <input type="password" name="password" required>
      </div>
      <br>
      <button type="submit">Sign in</button>
   </form>
</body>
</html>
