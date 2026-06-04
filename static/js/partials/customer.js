export class FormValidator {
    constructor(myform) {
        this.__myForm = myform;
        this.submitHandler();

    }
    submitHandler(){
        this.__myForm.addEventListener('submit', (event) =>{
            event.preventDefault();
            var validationMessages = [];
            console.log('kkkjjjjj')
            let formElements = this.__myForm.getElementsByTagName("input");
            for (let i = 0; i < formElements.length; i++) {
                const element = formElements[i];
                let elementValidations = element.dataset.validation;
                if (elementValidations) {
                    let elementValidationArray = elementValidations.split(" ");
                    for (let j = 0; j < elementValidationArray.length; j++) {
                        const func = elementValidationArray[j];
                        var message = this[func](element);
                        if (message.length > 0) {
                            validationMessages.push(message);
                            element.setCustomValidity(message);
                            element.reportValidity();
                        }
                    }
                }

            }

        })
    }
    notEmpty(element) {
        let label = element.dataset.label;
        if (element.value === "") {
            console.log(element);

            element.setCustomValidity("فیلد" + " " + label + " " + "نباید خالی بماند");
            element.reportValidity();
            return "فیلد" + " " + label + " " + "نباید خالی بماند";
        }
        return "";
    }

    isMobile(element) {
        let label = element.dataset.label;
        const re = /^09[0|1|2|3][0-9]{8}$/;
        if (!re.test(element.value)) {
            element.setCustomValidity("قالب" + " " + label + " " + "نادرست است");
            element.reportValidity();
            return "قالب" + " " + label + " " + "نادرست است";
        }
        return "";
    }
}