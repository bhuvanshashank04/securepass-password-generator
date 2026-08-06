function copyPassword() {

    const password = document.getElementById("password");

    if(password.value === ""){
        alert("Generate a password first.");
        return;
    }

    navigator.clipboard.writeText(password.value);

    alert("Password copied successfully!");
}


function togglePassword(){

    const password = document.getElementById("password");

    if(password.type==="password"){
        password.type="text";
    }
    else{
        password.type="password";
    }

}


window.onload=function(){

    const password=document.getElementById("password");

    if(password.value!==""){
        password.type="password";
    }

}