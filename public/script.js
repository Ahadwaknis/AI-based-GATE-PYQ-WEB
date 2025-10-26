document.getElementById("toggle-password").addEventListener("click", () => {
  const passwordInput = document.getElementById("password");
  const isPassword = passwordInput.type === "password";
  passwordInput.type = isPassword ? "text" : "password";
});

document.getElementById("login-form").addEventListener("submit", (e) => {
  e.preventDefault();
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  // Simulate login
  if (email === "test@example.com" && password === "password123") {
    alert("Login successful!");
    // Redirect or load next page here
  } else {
    alert("Invalid email or password.");
  }
});

