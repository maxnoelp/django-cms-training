# theme/cms_components.py
from django import forms
from djangocms_link.fields import LinkFormField

from djangocms_frontend.component_base import CMSFrontendComponent
from djangocms_frontend.component_pool import components
from djangocms_frontend.contrib.image.fields import ImageFormField


@components.register
class MyHeroComponent(CMSFrontendComponent):
    class Meta:
        # declare plugin properties
        name = "My Hero Component"  # Name displayed in the CMS admin interface
        render_template = (
            "components/hero.html"  # Template used to render the component
        )
        allow_children = True  # Allow child plugins inside this component
        child_classes = ["TextLinkPlugin"]  # Restrict child plugins to MyButton only
        mixins = [
            "Background",
            "Spacing",
            "Responsive",
            "Attributes",
            "Title",
        ]

    title = forms.CharField(required=True)
    slogan = forms.CharField(required=True, widget=forms.Textarea)
    hero_image = ImageFormField(required=True)

    def get_short_description(self):
        return self.title


@components.register
class MyButton(CMSFrontendComponent):
    class Meta:
        name = "Button"
        render_template = "components/buttons.html"
        allow_children = False

    text = forms.CharField(required=True)
    link = LinkFormField()

    def get_short_description(self):
        return self.text
