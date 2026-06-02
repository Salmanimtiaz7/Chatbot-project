import os
from retriever import HandbookRetriever

class EmployeeHandbookChatbot:
    """Chatbot for answering Employee Handbook questions."""
    
    def __init__(self):
        """Initialize the chatbot with retriever."""
        print("Initializing Employee Handbook Chatbot...")
        self.retriever = HandbookRetriever()
        print("✓ Chatbot ready!\n")
    
    def answer_question(self, question, top_k=3):
        """
        Answer a question about the handbook.
        
        Args:
            question: User's question
            top_k: Number of relevant sections to retrieve
            
        Returns:
            Answer string
        """
        # Retrieve relevant sections
        results = self.retriever.retrieve(question, top_k=top_k)
        
        if not results or all(r['score'] < 0.3 for r in results):
            return "I couldn't find relevant information in the handbook about your question. Please try rephrasing or ask about specific topics like leave policies, benefits, conduct rules, salary, or employment terms."
        
        # Format response
        answer = "Based on the MTBC Employee Handbook:\n\n"
        
        for i, result in enumerate(results, 1):
            if result['score'] > 0.3:  # Only include relevant results
                answer += f"--- Relevant Section {i} ---\n"
                answer += result['text'][:500] + "...\n\n" if len(result['text']) > 500 else result['text'] + "\n\n"
        
        return answer
    
    def chat_interactive(self):
        """Run interactive chat mode."""
        print("=" * 60)
        print("MTBC Employee Handbook Chatbot")
        print("=" * 60)
        print("\nAsk any questions about MTBC employee policies and benefits.")
        print("Type 'exit' or 'quit' to end the conversation.\n")
        
        while True:
            try:
                question = input("You: ").strip()
                
                if not question:
                    continue
                
                if question.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                    print("\nThank you for using MTBC Employee Handbook Chatbot. Goodbye!")
                    break
                
                print("\nChatbot: ", end="")
                answer = self.answer_question(question)
                print(answer)
                print()
            
            except KeyboardInterrupt:
                print("\n\nChat ended. Goodbye!")
                break
            except Exception as e:
                print(f"\nError: {str(e)}")
                print("Please try again.\n")

def main():
    """Main entry point."""
    chatbot = EmployeeHandbookChatbot()
    chatbot.chat_interactive()

if __name__ == "__main__":
    main()
