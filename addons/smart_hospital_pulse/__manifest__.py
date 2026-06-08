{
    "name": "Smart Hospital Pulse",
    "version": "17.0.1.0.0",
    "summary": "Simulated IoT heart-rate monitoring and automated triage",
    "description": """
        Project Pulse receives simulated IoT heart-rate readings,
        updates CRM triage tickets, raises emergency priority,
        and posts critical alerts in the chatter.
    """,
    "author": "Smart Hospital ERP Team",
    "category": "Healthcare/CRM",
    "license": "LGPL-3",
    "depends": [
        "crm",
        "mail",
    ],
    "data": [
        "views/crm_triage_views.xml",
    ],
    "installable": True,
    "application": True,
    "auto_install": False,
}