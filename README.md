\# AI-Assisted Box Selection System



\## Project Overview



This project is a Django-based shipping box recommendation system for an e-commerce platform.



When a customer places an order, the system evaluates the products in the order and recommends a suitable shipping box based on:



\- Product dimensions

\- Product weight

\- Box internal dimensions

\- Box maximum weight capacity

\- Box cost



The system selects the lowest-cost suitable box.



\## Problem Statement



An e-commerce warehouse may have multiple shipping boxes with different dimensions, weight capacities, and costs.



The goal of this application is to automatically determine which available box is suitable for an order.



The system should:



1\. Calculate the total order weight.

2\. Check whether the order exceeds a box's maximum weight.

3\. Check whether products can fit within the box dimensions.

4\. Check the total product volume against the box volume.

5\. Find all suitable boxes.

6\. Recommend the lowest-cost suitable box.

7\. Return an appropriate response when no suitable box is available.



\## Technology Stack



\- Python

\- Django

\- SQLite

\- Django Test Framework

\- JSON API



\## Project Structure



```text

box selection system/

│

├── config/

│   ├── settings.py

│   ├── urls.py

│   └── ...

│

├── shipping/

│   ├── models.py

│   ├── views.py

│   ├── services.py

│   ├── tests.py

│   ├── admin.py

│   └── migrations/

│

├── manage.py

├── requirements.txt

├── TEST\_OUTPUT.md

├── AI\_USAGE.md

├── README.md

└── .gitignore

