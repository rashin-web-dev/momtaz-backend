
if (window.location.href.match(/\/(add)/)) {
    // alert('kjbb');
    console.log('adddd')
    document.addEventListener("DOMContentLoaded", function(event){
        document.querySelector('.inline-group .tabular fieldset.module').style.display = 'none';
    });

}
document.addEventListener("DOMContentLoaded", function(event){
    if(document.getElementById('id_rank').value == "Student") {
        fieldset = document.querySelectorAll('fieldset.module.aligned')[2]
        fieldset.style.display = 'none';
    

    }
});


document.addEventListener("DOMContentLoaded", function(event){
    if(document.getElementById('id_rank').value == "Teacher" ) {

        // document.getElementById('id_teacher-0-more_information').setAttribute('placeholder', 'معرفی بیشتر');
        // document.getElementById('id_teacher-0-education').setAttribute('placeholder', 'تحصیلات');
        // document.getElementById('id_teacher-0-work_experience').setAttribute('placeholder', 'سوابق شغلی');
        // document.getElementById('id_teacher-0-Skills').setAttribute('placeholder', 'مهارت ها');
        document.querySelector('thead').style.display = 'none';
        // document.querySelectorAll('.inline-group .tabular tr.has_original td').style.display = 'inline';

        level = document.createElement('div');
        text_level = document.createTextNode('سطح تدریس');
        level.appendChild(text_level);
        level.classList.add('my_label');
        document.getElementById('id_teacher-0-level').prepend(level);

        lang = document.createElement('div');
        text_lang = document.createTextNode('نوع زبان');
        lang.appendChild(text_lang);
        lang.classList.add('my_label');
        document.querySelector('.field-language').prepend(lang);
        // document.querySelector('field-language').insertBefore(lang, before);

        info = document.createElement('div');
        text_info = document.createTextNode('معرفی بیشتر:');
        info.appendChild(text_info);
        info.classList.add('my_label');
        document.querySelector('.field-more_information').prepend(info);

        education = document.createElement('div');
        text_education = document.createTextNode('تحصیلات:');
        education.appendChild(text_education);
        education.classList.add('my_label');
        document.querySelector('.field-education').prepend(education);

        expr = document.createElement('div');
        text_expr = document.createTextNode('سوابق شغلی:');
        expr.appendChild(text_expr);
        expr.classList.add('my_label');
        document.querySelector('.field-work_experience').prepend(expr);

        skill= document.createElement('div');
        text_skill = document.createTextNode(' مهارت ها:');
        skill.appendChild(text_skill);
        skill.classList.add('my_label');
        document.querySelector('.field-Skills').prepend(skill);

        video = document.createElement('div');
        text_video = document.createTextNode('افزودن ویدیو');
        video.appendChild(text_video);
        video.classList.add('my_label');
        document.querySelector('.field-main_video').prepend(video);

        branch = document.createElement('div');
        text_branch = document.createTextNode('شعبه');
        branch.appendChild(text_branch);
        branch.classList.add('my_label');
        document.querySelector('.field-branch').prepend(branch);

        active = document.createElement('div');
        text_active = document.createTextNode('وضعیت استاد');
        active.appendChild(text_active);
        active.classList.add('my_label');
        document.querySelectorAll('.field-is_active')[2].prepend(active);

        slug = document.createElement('div');
        text_slug = document.createTextNode('slug');
        slug.appendChild(text_slug);
        slug.classList.add('my_label');
        document.querySelector('.field-slug').prepend(slug);
        // document.getElementById('id_teacher-0-slug').setAttribute('placeholder', 'slug');

        del = document.createElement('div');
        text_del = document.createTextNode('حذف?');
        del.appendChild(text_del);
        del.classList.add('my_label');
        del.classList.add('delete_label');
        document.querySelector('.dynamic-teacher .delete').prepend(del);

    }
});



