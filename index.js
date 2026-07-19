function validateCity(cityValue){
    if(cityValue === ""){
        document.getElementById("for-input-errors").innerHTML="City Name is Required !"
        return false
    }
    else if (cityValue.length < 3){
        document.getElementById("for-input-errors").innerHTML="City Name is too short !"
        return false
    }
    else if (!/^[A-Za-z\s]+$/.test(cityValue)){
        document.getElementById("for-input-errors").innerHTML="City Name should contain letters only !"
        return false
    }
    else return true
}


function sendCity(){
    const cityValue = document.getElementById("exampleFormControlInput1").value;
    if (validateCity(cityValue) === true){
        const request = new XMLHttpRequest();
        request.onload=function(){
            if(request.status === 200){
                const data = JSON.parse(this.responseText);
                document.getElementById("result").classList.remove("d-none");
                document.getElementById("Weather-temperature").value= data.temperature +"°C";
                document.getElementById("Weather-time").value= data.time;
                document.getElementById("city-header").innerHTML= cityValue+ '\'s'+ " Weather";

            }
            else if(request.status === 404){
                document.getElementById("for-input-errors").innerHTML="City Not Found !";
            }
            else {
                document.getElementById("for-input-errors").innerHTML="Something went wrong" + " Status:" + request.status;
            }
            }
            request.open(
            "GET",
            "http://localhost:8000/weather?city="+ cityValue,
            true
            );
            request.send();
    }

}