package main

import (
	"fmt"
	"strings"
)

//setup struct
type Booking struct {
	FirstName string
	LastName  string
	Email     string
	Tickets   int
}

func main() {
	//basic setup
	capacity := 50
	remainingTickets := capacity

	sessions := [3]string{"Go Programming", "Web Development", "Databases"}

	bookings := []Booking{}

	fmt.Println("Welcome to the Software Development Conference!")
	fmt.Println("Conference Sessions:")

	for _, session := range sessions {
		fmt.Println(session)
	}

	//main loop structure
	for remainingTickets > 0 {
		fmt.Println("\nRemaining tickets:", remainingTickets)

		//get the input
		booking := getInput()

		//validate the booking is good
		if validateBooking(booking, remainingTickets) {
			bookings = append(bookings, booking)
			remainingTickets -= booking.Tickets

			fmt.Printf("Thank you %s %s for booking %d tickets!\n",
				booking.FirstName, booking.LastName, booking.Tickets)

			fmt.Println("Confirmation email:", booking.Email)

			displayBookings(bookings, remainingTickets)
		} else {
			fmt.Println("Invalid booking. Please try again.")
		}

		if remainingTickets == 0 {
			fmt.Println("The conference is sold out!")
			break
		}

		var choice string

		fmt.Print("Would you like to make another booking? (yes/no): ")
		fmt.Scanln(&choice)

		if choice != "yes" {
			break
		}
	}

	displaySummary(bookings, capacity, remainingTickets)
}

func getInput() Booking {
	var booking Booking

	//gather the input for the booking
	fmt.Print("Enter first name: ")
	fmt.Scanln(&booking.FirstName)

	fmt.Print("Enter last name: ")
	fmt.Scanln(&booking.LastName)

	fmt.Print("Enter email: ")
	fmt.Scanln(&booking.Email)

	fmt.Print("Enter number of tickets: ")
	_, err := fmt.Scanln(&booking.Tickets)

	if err != nil {
		booking.Tickets = 0
		var invalidInput string
		fmt.Scanln(&invalidInput)
	}

	return booking
}

func validateBooking(booking Booking, remainingTickets int) bool {
	//make sure the booking is valod
	if booking.FirstName == "" || booking.LastName == "" {
		fmt.Println("Names cannot be blank.")
		return false
	}

	if !strings.Contains(booking.Email, "@") ||
		!strings.Contains(booking.Email, ".") {
		fmt.Println("Invalid email address.")
		return false
	}

	if booking.Tickets <= 0 {
		fmt.Println("Tickets must be a positive whole number.")
		return false
	}

	if booking.Tickets > remainingTickets {
		fmt.Println("Not enough tickets available.")
		return false
	}

	return true
}

func displayBookings(bookings []Booking, remainingTickets int) {
	//show each booking already booked
	fmt.Println("\n--- Customer Bookings ---")

	for _, booking := range bookings {
		fmt.Println(booking.FirstName, booking.LastName,
			booking.Email, booking.Tickets)
	}

	fmt.Println("Remaining tickets:", remainingTickets)
}

func displaySummary(bookings []Booking, capacity int, remainingTickets int) {
	//display the total summary
	fmt.Println("\n--- Final Summary ---")
	fmt.Println("Total bookings:", len(bookings))
	fmt.Println("Tickets sold:", capacity-remainingTickets)

	displayBookings(bookings, remainingTickets)
}
