#include <stdio.h>
#include <stdlib.h>
#include <time.h>
int main() {
    int n,a,test=0;
    printf("   Guess the number !\n");
    srand(time(NULL));
    n = rand() % 100 + 1;
    while (test==0)
    {
        printf("Enter a number: ");
        scanf("%d", &a);
        if (a > n) {
            printf("Too high!  Guess again:");
        } else if (a < n) {
            printf("Too low!  Guess again:");
        } else {
            printf("Congratulations! You guessed the number!\n");
            test=1;
        }
    }
    printf("\nThank you for playing !\n");
    return 0;
}
