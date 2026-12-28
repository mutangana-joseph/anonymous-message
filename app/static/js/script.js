const messageInput=document.getElementById("message");
const messageForm = document.getElementById("message-form");
const messageFeedback = document.getElementById("feedback");

messageForm.addEventListener("submit", function(event){
    event.preventDefault();

    const message = messageInput.value.trim();
    const messageData ={
        message: message
    }
    const jsonData = JSON.stringify(messageData);
    fetch("/api/message/", {
        method:"POST", 
        headers:{"Content-Type":"application/json"},
        body:jsonData
    })
    .then(function(response){
        
        return response.json();
    })
    .then(function(data){
        
        if(data.error){
            messageFeedback.style.display="block";
            messageFeedback.classList.remove("success");
            messageFeedback.innerHTML = `<i class="fas fa-exclamation-circle"></i> ${data["error"]}`;

            setTimeout(function(){
                messageFeedback.style.display = "none";
            },2000);
        }
        if(data.success){
            messageFeedback.style.display = "block";
            messageFeedback.classList.add("success");
            messageFeedback.innerHTML = `<i class="fas fa-check-circle"></i> ${data["success"]}`;
            messageInput.value="";
            setTimeout(function () {
                messageFeedback.style.display = "none";
            }, 2000);
        }
       
    })
})