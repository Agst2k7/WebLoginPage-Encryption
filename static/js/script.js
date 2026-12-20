console.log("script imported")

document.getElementById("loginForm").addEventListener("submit", function (e){
       e.preventDefault();

       const user = document.getElementById("user_input").value;
       const password = document.getElementById("pwd_input").value;
       console.log("user: "+user, "pwd:"+password)

       fetch("/auth", {
              method: "POST",
              headers: {
                     "Content-Type": "application/json"
              },
              body: JSON.stringify({
                     user: user,
                     pwd: password,
              })
       })

       .then(res => {
              if (!res.ok) throw new Error("Invalid login");
              return res.json();
       })
       .then(data => {
              if (data.success) {
                     window.location.href= "/userpainel"
              }
       })
       .catch(() => {
              document.getElementById("error").innerText = "User or pass invalid"
       });
});

