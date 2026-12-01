package main

import (
    "fmt"
)

func main() {
    var grades []int
    var num int

	//loop through to get 5 grades
    for i := 0; i < 5; i++ {
        fmt.Printf("Enter grade %d: ", i+1)

		//get the num and the error if there is one
        _, err := fmt.Scanln(&num)

        if err != nil || num < 0 || num > 100 {
            fmt.Println("Invalid input. Please enter an integer between 0 and 100.")
            i--
			continue
        }

        grades = append(grades, num)
    }

	//call the functions to get the correct info about the report
    average := average(grades)
    highest := highest(grades)
    lowest := lowest(grades)
    letterGrade := letterGrade(average)

	//use the data to print the report
    fmt.Println("Student Grade Report")
    fmt.Printf("Average: %.2f\n", average)
    fmt.Printf("Highest: %d\n", highest)
    fmt.Printf("Lowest: %d\n", lowest)
    fmt.Printf("Letter Grade: %s\n", letterGrade)
}

//function to calc average
func average(grades []int) float64 {
    sum := 0

    for i := 0; i < len(grades); i++ {
        sum += grades[i]
    }

    return float64(sum) / float64(len(grades))
}

//function to calc highest
func highest(grades []int) int {
    highest := grades[0]

    for i := 1; i < len(grades); i++ {
        if grades[i] > highest {
            highest = grades[i]
        }
    }

    return highest
}

//function to calc lowest
func lowest(grades []int) int {
    lowest := grades[0]

    for i := 1; i < len(grades); i++ {
        if grades[i] < lowest {
            lowest = grades[i]
        }
    }

    return lowest
}

//function to return letterGrade based on average
func letterGrade(average float64) string {
    if average >= 90 {
        return "A"
    } else if average >= 80 {
        return "B"
    } else if average >= 70 {
        return "C"
    } else if average >= 60 {
        return "D"
    } else {
        return "F"
    }
}