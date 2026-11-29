from setuptools import find_namespace_packages
from setuptools import setup

import os


version = '3.5.2.dev0'

tests_require = [
    'ftw.testing',
    'ftw.builder',
    'ftw.testbrowser',
    'plone.app.testing',
    'plone.resource',
]

setup(name='ftw.slider',
      version=version,
      description='Slider content type for Plone.',
      long_description=open('README.rst').read() + '\n' +
      open(os.path.join('docs', 'HISTORY.txt')).read(),

      # Get more strings from
      # http://pypi.python.org/pypi?:action=list_classifiers
      classifiers=[
          'Framework :: Plone :: 4.3',
          'Framework :: Plone :: 5.1',
          'Framework :: Plone',
          'Programming Language :: Python',
      ],
      keywords='',

      author='4teamwork AG',
      author_email='mailto:info@4teamwork.ch',
      url='https://github.com/4teamwork/ftw.slider',
      license='GPL2',

      # PEP 420 native namespace: "ftw" isn't listed as a package.
      packages=find_namespace_packages(include=['ftw.*']),
      include_package_data=True,
      zip_safe=False,

      install_requires=[
          'ftw.upgrade',
          'ftw.referencewidget',
          'setuptools',
          'Products.GenericSetup',
          'Products.CMFCore',
          'Products.CMFPlone',
          'plone.api',
          'plone.app.jquery >= 1.7.2',
          'plone.behavior',
          'plone.namedfile',
          'plone.dexterity',
          'plone.app.dexterity',
      ],
      tests_require=tests_require,
      extras_require=dict(tests=tests_require),

      entry_points='''
      # -*- Entry points: -*-
      [z3c.autoinclude.plugin]
      target = plone
      ''',
      )
