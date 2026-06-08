# Smart Mobile Hospital ERP System

A complete Smart Mobile Hospital ERP solution built with **Odoo 17**, **PostgreSQL 15**, and **Docker Compose**.

The project integrates emergency medical triage, ambulance and fleet management, pharmaceutical inventory, procurement, maintenance, recruitment, field rationing, and simulated IoT heart-rate monitoring.

## Project Overview

The system is designed to support mobile hospitals, ambulances, field clinics, and disaster-response teams operating in remote or high-risk areas.

It combines standard Odoo applications with custom Python and XML modules to manage:

* Emergency medical cases
* Patient records
* Ambulance and fleet operations
* Medical equipment maintenance
* Pharmaceutical inventory
* Lot and expiration tracking
* Purchase and vendor billing workflows
* Recruitment of emergency medical staff
* Field meal and ration delivery
* Simulated IoT patient-vital monitoring

## Technologies

* Odoo 17
* Python 3
* XML and XPath
* PostgreSQL 15
* Docker Compose
* Odoo ORM
* Odoo HTTP Controllers
* REST-style JSON API
* Postman
* Git and GitHub

## Main Odoo Applications

* CRM
* Contacts
* Fleet
* Maintenance
* Inventory
* Purchase
* Invoicing
* Recruitment
* Website and Online Jobs
* Employees and Skills
* Calendar
* Projects
* Lunch
* Point of Sale

## Custom Modules

### Smart Hospital Core

Module name:

```text
smart_hospital_core
```

This module extends the Odoo Recruitment application.

It inherits the `hr.applicant` model and adds:

* Medical License Number
* License Expiry Date

The fields are added to the Applicant form using XML view inheritance and XPath.

### Smart Hospital Pulse

Module name:

```text
smart_hospital_pulse
```

Project Pulse simulates the integration between an external IoT heart-rate monitor and an Odoo CRM emergency ticket.

It extends the `crm.lead` model and adds:

* Patient Heart Rate
* Critical IoT Alert

When the patient heart rate is below `40 BPM` or above `140 BPM`, the module automatically:

1. Changes the CRM ticket priority to three stars.
2. Activates the critical IoT alert.
3. Posts a critical warning in the ticket Chatter.
4. Displays the heart-rate reading as a visual red alert.

The automated Chatter warning is:

```text
SYSTEM OVERRIDE: CRITICAL VITALS DETECTED.
```

## IoT API Endpoint

Project Pulse provides the following endpoint:

```text
POST /api/hospital/vitals/update
```

Required headers:

```text
Content-Type: application/json
X-API-Key: your-api-key
```

Example JSON request:

```json
{
  "ticket_id": 12,
  "heart_rate": 155
}
```

Example successful response:

```json
{
  "success": true,
  "message": "Patient vitals updated successfully.",
  "ticket_id": 12,
  "heart_rate": 155,
  "priority": "3",
  "is_critical": true
}
```

## Project Structure

```text
odoo-docker/
├── addons/
│   ├── smart_hospital_core/
│   └── smart_hospital_pulse/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── test_pulse.py
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/smart-hospital-odoo.git
cd smart-hospital-odoo
```

### 2. Create the environment file

```bash
cp .env.example .env
```

Example `.env` values:

```env
POSTGRES_DB=postgres
POSTGRES_USER=odoo
POSTGRES_PASSWORD=odoo
```

### 3. Start Docker services

```bash
docker compose up -d
```

### 4. Open Odoo

Open:

```text
http://localhost:8069
```

### 5. Update the Apps list

Inside Odoo:

```text
Apps → Update Apps List
```

### 6. Install the custom modules

Search for and install:

```text
Smart Hospital Core
Smart Hospital Pulse
```

## Configure the Project Pulse API Key

Activate Developer Mode in Odoo, then open:

```text
Settings
→ Technical
→ Parameters
→ System Parameters
```

Create the following parameter:

```text
Key: smart_hospital_pulse.api_key
Value: your-secret-api-key
```

Do not commit the real API key to GitHub.

## Test the IoT Integration

Export the API key:

```bash
export PULSE_API_KEY="your-secret-api-key"
```

Run the simulation script:

```bash
python3 test_pulse.py
```

The script sends a simulated heart-rate reading to Odoo.

You may also test the endpoint using Postman.

## Main Implemented Features

### Role-Based Access Control

The project defines functional roles such as:

* System Administrator
* Medical Operations Manager
* Doctor or Clinician
* Receptionist or Dispatcher
* Medical Inventory Officer
* Procurement Manager
* Maintenance Technician
* Accountant or Invoicing Officer
* HR or Recruitment Officer

### Emergency Tele-Triage

Odoo CRM is repurposed as an emergency medical triage system.

Pipeline stages include:

```text
New Alert
→ Tele-Triage Diagnosis
→ Active Dispatch
→ On-Site Care
→ Resolved
```

CRM stars represent medical urgency:

* 1 Star: Low
* 2 Stars: Medium
* 3 Stars: High or Critical

### Patient Records

Odoo Contacts is used as a Master Patient Index.

Patient records may include:

* Blood type
* Allergies
* Chronic conditions
* Emergency contact information
* Internal clinical notes

### Fleet and Mobile Warehousing

Each ambulance or mobile hospital unit can be linked to a dedicated inventory location, such as:

```text
WH/Ambulance Unit 01
```

This allows the system to track the medical inventory stored inside each vehicle.

### Pharmaceutical Tracking

The project supports:

* Lot tracking
* Serial-number tracking
* Expiration dates
* Batch recalls
* Internal stock transfers
* Reordering rules

### Procurement and 3-Way Matching

The purchase workflow includes:

```text
Request for Quotation
→ Purchase Order
→ Warehouse Receipt
→ Vendor Bill
```

Vendor bills can be generated based on received quantities to support 3-way matching.

### Biomedical Maintenance

Medical equipment can be registered in the Maintenance application and associated with ambulances or mobile units.

Examples include:

* Portable ventilators
* Mobile X-ray machines
* Vital-sign monitors

Preventive maintenance and calibration activities can be scheduled periodically.

### Emergency Recruitment

The Recruitment and Website applications are used to publish emergency medical jobs and receive online applications.

The custom Smart Hospital Core module stores applicant medical-license information.

### Field Rationing

The Lunch application is repurposed to manage daily meals and emergency rations for field medical teams.

### Simulated IoT Monitoring

The Project Pulse module receives heart-rate readings from Postman or a Python script and applies automatic medical triage logic.

## Security Notes

* The `.env` file is excluded from Git.
* API keys should be stored in Odoo System Parameters.
* Database volumes are not committed to GitHub.
* Do not publish production credentials.
* Do not execute `docker compose down -v` unless you intentionally want to delete the database volumes.

## Docker Commands

Start services:

```bash
docker compose up -d
```

Stop services without deleting data:

```bash
docker compose down
```

View running containers:

```bash
docker compose ps
```

View Odoo logs:

```bash
docker compose logs -f web
```

Restart Odoo:

```bash
docker compose restart web
```

## Author

Wesam Soulaiman

## License

This project was developed for educational and academic purposes.
