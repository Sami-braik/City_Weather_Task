function sendCity(){
    const cityValue = document.getElementById("exampleFormControlInput1").value;

    const request = new XMLHttpRequest();
    request.onload=function(){
        console.log("Status:", request.status);
        console.log("Response:", this.responseText);
        if(request.status === 200){
            const data = JSON.parse(this.responseText);
            document.getElementById("Weather-temperature").value= data.temperature +"°C";
            document.getElementById("Weather-time").value= data.time;
            document.getElementById("city-header").innerHTML= cityValue+ '\'s'+ " Weather";
        }
        else if(request.status === 400){
           alert("City Name is Required ! !");
        }
        else if(request.status === 404){
            alert("City Not Found !");
        }
        else {
            alert("Something went wrong" + "Status:" + request.status);
    }
    }
    request.open(
        "GET",
        "http://localhost:8000/weather?city="+ cityValue,
        true
    );
    request.send();
}