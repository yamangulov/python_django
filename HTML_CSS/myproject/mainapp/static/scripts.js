document.addEventListener("DOMContentLoaded", function(){
    var container = document.querySelector('.popup-container');
    var popupButtons = document.querySelectorAll('.open-popup');
    for (let i = 0; i < popupButtons.length; i++) {
        popupButtons[i].addEventListener('click', function(){
            container.style.display = 'flex';
        });
    }
    container.addEventListener('click', function(event){
        if(event.target == container) {
            container.style.display = 'none';
        }
    });
    document.getElementById('sendForm').addEventListener('submit', function(e){
        e.preventDefault();
        var formData = new FormData(this);
        fetch('/send_images/', {
            method: 'POST',
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                alert('Архив с изображениями отправлен на вашу почту!');
            } else {
                alert('Ошибка: ' + data.message);
            }
            container.style.display = 'none';
        })
        .catch(err => {
            alert('Ошибка отправки');
            container.style.display = 'none';
        });
    });
});
