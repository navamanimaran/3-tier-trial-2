document.getElementById("loginButton").addEventListener("click", function () {
    const backendURL = "http://backendLB-888478911.us-east-1.elb.amazonaws.com/login"; 
    
    // 1. Grab the values the user typed
    const usernameInput = document.getElementById("username").value;
    const passwordInput = document.getElementById("password").value;

    fetch(backendURL, {
        method: "POST", // Changed to POST to send data safely
        headers: {
            "Content-Type": "application/json"
        },
        // 2. Send the values to Python
        body: JSON.stringify({ username: usernameInput, password: passwordInput })
    })
    .then(response => {
        if (!response.ok) {
            // Check for wrong password (401 error)
            if (response.status === 401) throw new Error("Invalid Credentials");
            throw new Error("Network error");
        }
        return response.json();
    })
    .then(data => {
        document.getElementById("response").innerText = 
            `Welcome, ${data.user.username}! Login Successful.`;
        document.getElementById("response").style.color = "green";
    })
    .catch(error => {
        console.error("Error:", error);
        document.getElementById("response").innerText = error.message;
        document.getElementById("response").style.color = "red";
    });
});