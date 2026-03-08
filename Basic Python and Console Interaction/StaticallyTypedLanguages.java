public class MyProgram
{
    public static void main(String[] args)
    {
        int x = 10;     // x is an integer
        String message = "Hello";   // message is a string

        // Print the type of x
        System.out.println("Type of x: " + ((Object)x).getClass().getName());

        // Print the type of message
        System.out.println("Type of message: " + message.getClass().getName());
    }
}