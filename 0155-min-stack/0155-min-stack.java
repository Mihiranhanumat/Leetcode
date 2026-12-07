class MinStack {
    private Deque<Integer> stack = new ArrayDeque<>();
    private Deque<Integer> minstack = new ArrayDeque<>();

    public MinStack() {
               
    }
    
    public void push(int value) {
        stack.push(value);

        if(minstack.isEmpty()|| value <= minstack.peek()){
            minstack.push(value);
        }
    }
    
    public void pop() {
        int removed = stack.pop();
        if(removed == minstack.peek()){
            minstack.pop();
        }
        
    }
    
    public int top() {
        return stack.peek();
    }
    
    public int getMin() {
        return minstack.peek();
    }
}

/**
 * Your MinStack object will be instantiated and called as such:
 * MinStack obj = new MinStack();
 * obj.push(value);
 * obj.pop();
 * int param_3 = obj.top();
 * int param_4 = obj.getMin();
 */