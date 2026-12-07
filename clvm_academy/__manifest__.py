{
    "name": "CLVM Academy",
    "summary": "Contract and vendor management training inside Odoo eLearning",
    "description": """
Lessons on contract and vendor management, a knowledge test and two certificates
of participation, built on the standard Odoo eLearning app. Available in English
and Dutch.
""",
    "author": "CLVM",
    "website": "https://www.clvm.nl/",
    "support": "info@clvm.nl",
    "version": "19.0.1.4.0",
    "category": "Website/eLearning",
    "license": "Other OSI approved licence",
    "depends": ["website_slides_survey"],
    "data": ["data/academy.xml"],
    "assets": {"web.assets_frontend": ["clvm_academy/static/src/scss/lessons.scss"]},
    "images": ["static/description/cover.png"],
    "installable": True,
    "application": False,
}
