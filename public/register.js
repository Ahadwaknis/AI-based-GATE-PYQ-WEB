document.getElementById("register-form").addEventListener("submit", function (e) {
  e.preventDefault();

  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;
  const confirm = document.getElementById("confirm").value;

  // Basic checks
  if (!email || !password || !confirm) {
    alert("Please fill in all fields.");
    return;
  }

  if (password !== confirm) {
    alert("Passwords do not match.");
    return;
  }

  if (password.length < 6) {
    alert("Password must be at least 6 characters long.");
    return;
  }

  // Get existing users from localStorage
  const users = JSON.parse(localStorage.getItem("users")) || [];

  // Check for duplicate email
  const userExists = users.some(user => user.email === email);
  if (userExists) {
    alert("User with this email already exists.");
    return;
  }

  // Add new user
  users.push({ email, password });
  localStorage.setItem("users", JSON.stringify(users));

  alert("Registration successful! Redirecting to login...");
  window.location.href = "index.html";
});
