// refresh captcha
// $('.captcha').click(function () {
//     $.getJSON("/captcha/refresh/", function (result) {
//         $('.captcha').attr('src', result['image_url']);
//         $('#id_captcha_0').val(result['key'])
//     });
// });

////////////////////////////////////////////////



const logo = document.querySelector('.board_div img');
    
$(document).ready(function(){

    $(logo).addClass("animate");
    that = this
    setTimeout(function() {
        $(logo).removeClass('animate');
    }, 300)
    
        
}) 



// ------------- password eye -------------------------------



//$(document).ready(function(){
    //console.log('one');
    //$('.video_gallery').mouseenter(function(){
    //    $('.video_gallery')[0].attr('controls','') 
    //    alert('jjjjjj');
    //})
    //$('.video_gallery').mouseout(function(){
    //    $('.video_gallery')[0].removeAttr('controls','') 
    //})  
    //// if ($('.video_gallery').play)
    ////     console.log('kkkkkkkkkk');
//}) 


    



const togglePassword = document
    .querySelector('#eye');
    const togglerePassword = document
    .querySelector('#eye2');
const password = document.querySelector('input[id="id_password1"]');
const repassword = document.querySelector('input[id="id_password2"]');
togglePassword.addEventListener('click', () => {
    const type = password
        .getAttribute('type') === 'password' ?
        'text' : 'password';
    password.setAttribute('type', type);
    // this.classList.toggle('bi-eye');

});
togglerePassword.addEventListener('click', () => {
    const type = repassword
        .getAttribute('type') === 'password' ?
        'text' : 'password';
        repassword.setAttribute('type', type);
    // this.classList.toggle('bi-eye');

});



// const togglePassword = document.querySelector('#eye');
// const slash = document.getElementById('slash').classList;
// const password = document.querySelector('input[id^="id_password"]');
// togglePassword.addEventListener('click', () => {
//     slash.toggle('fa fa-eye');
//     const type = password
//         .getAttribute('type') === 'password' ?
//         'text' : 'password';
//     password.setAttribute('type', type);
//     this.classList.toggle('bi-eye');

// });
	


	
	
	




























// var border = document.querySelectorAll('.pb-video');
// var vids = document.getElementsByTagName('video')
// // vids is an HTMLCollection
// console.log(vids.length)
// // if (vids[0].paused) {

// //   console.log("video is stopped");
// //   console.log(vids[0]);
// //   //DO SOMETING...
// // } else {
// //   console.log("video is playing");
// //   //DO SOMETHING...
// // }
// for (var i = 0; i < vids.length; i++) {
//   vids[0].addEventListener('play', reset);
//   vids[0].addEventListener('pause', reset);
//   vids[0].addEventListener('pause', reset);
//   if (vids[i].paused) {
//     border[i].style.backgroundColor = 'yellow';
    
//   }else{
//     console.log(vids[i])
//     border[i].style.backgroundColor = 'blue';
//   }

// }

