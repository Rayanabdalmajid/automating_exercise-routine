# Gym Class Booking Automation

A Python script built with Selenium that automatically books your gym classes, so you never miss a spot.

## How it works

1. Create an account on the gym's website first.
2. Run the script. It opens the gym website in Chrome and logs in with the email and password you provide.
3. It books all the **6 PM classes on Tuesdays and Thursdays**.
4. It then opens the bookings page to check that every class was registered.

## Features

- **Saved login session:** the script uses a dedicated Chrome profile, so the browser keeps its session between runs.
- **Automatic retries:** if the login fails because of a network issue, the script tries again, up to 7 times, until you're logged in.
- **Waitlist:** if a class is full, the script joins the waitlist.
- **Clear messages:** if a class is already booked, or you're already on its waitlist, the program prints a message to tell you.

## Built with

- Python
- `selenium` for browser automation

## Setup

1. Download or clone this repository.
2. Install Selenium with pip: `selenium`. You also need Google Chrome installed.
3. Add your gym account email and password to the script (or to a `.env` file if you use one).

## How to run

Run `main.py`.

