from django import forms


class RequestLoginCodeForm(forms.Form):
    email = forms.EmailField(label="Email")
    next = forms.CharField(required=False, widget=forms.HiddenInput)


class VerifyLoginCodeForm(forms.Form):
    code = forms.CharField(
        label="Код из письма",
        min_length=6,
        max_length=6,
        widget=forms.TextInput(
            attrs={"inputmode": "numeric", "autocomplete": "one-time-code"}
        ),
    )
    next = forms.CharField(required=False, widget=forms.HiddenInput)
