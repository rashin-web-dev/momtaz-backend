import re

from django.core.exceptions import ValidationError
from django.utils.translation import ugettext as _




class MinimumLengthValidator:
    def __init__(self, min_length=6):
        self.min_length = min_length

    def validate(self, password, user=None):
        if len(password) < self.min_length:
            raise ValidationError(
                _("رمز شما باید حداقل %(min_length)d کارکترباشد."),
                code='password_too_short',
                params={'min_length': self.min_length},
            )

    def get_help_text(self):
        return _(
            # "Your password must contain at least %(min_length)d characters."
            "رمز شما باید حداقل %(min_length)d کارکترباشد."
            % {'min_length': self.min_length}
        )

class NumberValidator(object):
    def validate(self, password, user=None):
        if not re.findall('\d', password):
            raise ValidationError(
                # _("The password must contain at least 1 digit, 0-9."),
                _("رمز شما باید شامل حداقل یک عدد باشد."),
                
                code='password_no_number',
            )

    def get_help_text(self):
        return _(
            # "Your password must contain at least 1 digit, 0-9."
            "رمز شما باید شامل حداقل یک عدد باشد."
        )


class UppercaseValidator(object):
    def validate(self, password, user=None):
        if not re.findall('[A-Z]', password):
            raise ValidationError(
                # _("The password must contain at least 1 uppercase letter, A-Z."),
                _("رمز شمابایدشامل حداقل یک حرف بزرگ A-Z باشد."),
                code='password_no_upper',
            )
    
    def get_help_text(self):
        return _(
            # "Your password must contain at least 1 uppercase letter, A-Z."
            "رمز شمابایدشامل حداقل یک حرف بزرگ A-Z باشد."
        )


class LowercaseValidator(object):
    def validate(self, password, user=None):
        if not re.findall('[a-z]', password):
            raise ValidationError(
                _("The password must contain at least 1 lowercase letter, a-z."),
                _("رمز شماباید شامل حداقل یک حرف کوچک a-z باشد."),
                code='password_no_lower',
            )

    def get_help_text(self):
        return _(
            # "Your password must contain at least 1 lowercase letter, a-z."
            "رمز شماباید شامل حداقل یک حرف کوچک a-z باشد."
        )
        
# class SymbolValidator(object):
#     def validate(self, password, user=None):
#         if not re.findall('[()[\]{}|\\`~!@#$%^&*_\-+=;:\'",<>./?]', password):
#             raise ValidationError(
#                 _("The password must contain at least 1 symbol: " +
#                     "()[]{}|\`~!@#$%^&*_-+=;:'\",<>./?"),
#                 code='password_no_symbol',
#             )

#     def get_help_text(self):
#         return _(
#             "Your password must contain at least 1 symbol: " +
#             "()[]{}|\`~!@#$%^&*_-+=;:'\",<>./?"
#         )