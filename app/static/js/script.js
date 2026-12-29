const messageInput=document.getElementById("message");
const messageForm = document.getElementById("message-form");
const messageFeedback = document.getElementById("feedback");
const messagesContainer = document.getElementById("messages");


function fetch_messages(){
    fetch("/api/message")
        .then(function (response) {
            return response.json()
        })
        .then(function (data) {


            if (data.success) {
                if (data.success.length === 0) {
                    const noMessage = document.createElement("div");
                    noMessage.className = "no-messages";
                    noMessage.textContent = "Messages appear here";
                    messagesContainer.append(noMessage);
                    return
                }
                data.success.forEach(element => {

                    const message = document.createElement("div");
                    const messageBody = document.createElement("div");
                    const sent_at = document.createElement("div");

                    message.className = "message";
                    messageBody.className = "body";
                    sent_at.className = "date-time";

                    messageBody.textContent = element.message_text;
                    sent_at.textContent = element.sent_at;
                    message.append(messageBody, sent_at);

                    messagesContainer.append(message);
                });

            }

        })

}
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

fetch_messages();