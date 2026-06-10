## Project Status
# Movie Ticket Booking System

## Overview

A backend-based Movie Ticket Booking System developed using Django REST Framework and MySQL. The system allows users to manage movies, theatres, shows, seats, and ticket bookings through REST APIs.

## Features

* JWT Authentication
* Movie Management API
* Theatre Management API
* Show Management API
* Seat Management API
* Ticket Booking API
* Double Booking Prevention
* PDF Ticket Generation
* MySQL Database Integration
* API Testing using Postman/Thunder Client

## Tech Stack

* Python
* Django
* Django REST Framework
* MySQL
* JWT Authentication
* ReportLab

## API Endpoints

### Authentication

* POST /api/token/

### Movies

* GET /api/movies/
* POST /api/movies/

### Theatres

* GET /api/theatres/
* POST /api/theatres/

### Shows

* GET /api/shows/
* POST /api/shows/

### Seats

* GET /api/seats/
* POST /api/seats/

### Bookings

* POST /api/bookings/

### PDF Ticket

* GET /api/ticket/<booking_id>/

## Key Implementations

* Designed relational database schema using MySQL.
* Implemented JWT-based authentication and authorization.
* Developed booking validation to prevent duplicate seat reservations.
* Generated downloadable PDF tickets using ReportLab.
* Built RESTful APIs using Django REST Framework.

## Future Enhancements

* Booking History API
* Cancel Ticket API
* Email Ticket Confirmation
* QR Code Integration
* Online Payment Gateway

## Author

Anurag Yadav
B.Tech CSE (AI)

git add README.md
git commit -m "Added README"
git push
