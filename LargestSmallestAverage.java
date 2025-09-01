package largestsmallestaverage;
//***************************************
//Brooklyn House
//Largest Smallest & Average of 10 #s given
//The purpose of this program is to calculate the smallest, largest, and average
//of ten numbers between 1 - 100
//*************************************** 
import java.util.*;
import java.util.Scanner;

public class LargestSmallestAverage {
    public static void main(String[] args) {
     
        //variables
        double sum = 0;
        double avg = 0.0;
        int smallest = 10;
        int largest = 0;
        
        Scanner input = new Scanner(System.in);
   
        int array[] = new int [10];
        System.out.println("Enter ten integers between 1 and 100, and I will tell you the smallest, largest, and average: ");
        
        for (int i = 0; i<array.length; i++){
            array[i] = input.nextInt();
        }

        for (int i = 1; i < array.length; i++ ) {
           if (array[i] > largest)
               largest = array[i];
           else if (array[i] < smallest)
               smallest = array[i];
        }
        
        for (int i = 0; i < array.length; i++ ) {
            sum = sum + array[i];
        }
        
        avg = sum/array.length;
       
        System.out.println("Largest: " + largest);
        System.out.println("Smallest: " + smallest);
        System.out.println("Average: " + avg);
    }
}
