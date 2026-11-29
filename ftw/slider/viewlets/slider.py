from Acquisition import aq_parent, aq_inner
from ftw.slider.interfaces import SLIDER_VIEW
from plone.app.layout.viewlets import ViewletBase
from zope.component import getMultiAdapter


class SliderViewlet(ViewletBase):

    def render(self):
        context = self.context

        context_state = getMultiAdapter((self.context, self.request), name="plone_context_state")
        if context_state.is_default_page():
            context = aq_parent(aq_inner(self.context))

        # @@contentlisting only exists on folderish contexts
        listing = context.restrictedTraverse('@@contentlisting', None)
        containers = listing(portal_type='ftw.slider.Container') if listing is not None else []
        self.container = len(containers) > 0 and containers[0].getObject() or None
        if self.container:
            view = self.container.restrictedTraverse(SLIDER_VIEW, None)
            if view:
                return view()
        return ''
