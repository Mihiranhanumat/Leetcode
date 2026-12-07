import java.util.Arrays;
import java.util.Stack;

class Solution {
    public int[] nextGreaterElements(int[] nums) { //bas scene yeh hai ki arraylist nahi banana hai , array return chahiye isliye wahi bana rahe hai apan .
        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, -1);
        Stack<Integer> st = new Stack<>();
        
        // Simulate a doubled array by iterating from 2n - 1 down to 0
        for (int i = 2 * n - 1; i >= 0; i--) {
            int curr = nums[i % n];
            
            // Pop elements smaller than or equal to current element
            while (!st.isEmpty() && st.peek() <= curr) {
                st.pop();
            }
            
            // Record answers only during the actual array pass (i < n)
            if (i < n && !st.isEmpty()) {
                res[i] = st.peek();
            }
            
            st.push(curr);
        }
        return res;
    }
}
