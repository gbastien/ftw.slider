def use_plone6_bundles(context):
    """The requirejs compiled bundle does not work with Plone 6, use slider-loader.js."""
    context.runImportStepFromProfile('profile-ftw.slider:default', 'plone.app.registry')
