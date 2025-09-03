import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class HelloJava {
    public static void main(String[] args) {
        String str = "INFIX";
        System.out.println(Arrays.toString(str.split("I")));
    }
    public List<? extends Object> list() {
         return new ArrayList<HelloJava>();
        //return new ArrayList<Object>();
    }
}
