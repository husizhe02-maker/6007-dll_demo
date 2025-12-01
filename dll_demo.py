import streamlit as st

# ---------------- Doubly Linked List Data Structure ----------------

class Node:
    def __init__(self, page):
        self.page = page
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self):
        self.current = None

    def visit(self, page):
        new_node = Node(page)

        # If no history yet:
        if self.current is None:
            self.current = new_node
            return

        # Cut off any forward history
        self.current.next = None

        # Link new node
        new_node.prev = self.current
        self.current.next = new_node
        self.current = new_node

    def back(self):
        if self.current and self.current.prev:
            self.current = self.current.prev

    def forward(self):
        if self.current and self.current.next:
            self.current = self.current.next

    def get_history(self):
        # Return list from head → tail
        node = self.current
        while node and node.prev:
            node = node.prev  # go to head

        result = []
        while node:
            result.append(node)
            node = node.next
        return result


# ---------------- Streamlit UI ----------------

st.title("Browser Back/Forward Demo (Doubly Linked List)")

# store object in session_state
if "browser" not in st.session_state:
    st.session_state.browser = BrowserHistory()

browser = st.session_state.browser

# Visit a new page
page = st.text_input("Enter a page name:")
if st.button("Visit"):
    if page.strip():
        browser.visit(page.strip())

# Navigation buttons
col1, col2 = st.columns(2)
with col1:
    st.button("⬅ Back", on_click=browser.back)
with col2:
    st.button("Forward ➡", on_click=browser.forward)

# Show current page
st.subheader("Current Page")
if browser.current:
    st.success(browser.current.page)
else:
    st.info("No pages visited yet.")

# Show doubly linked list
st.subheader("Doubly Linked List History")
nodes = browser.get_history()
if nodes:
    display = ""
    for n in nodes:
        if n is browser.current:
            display += f"[{n.page}]  <->  "
        else:
            display += f"{n.page}  <->  "
    display += "None"
    st.code(display)
else:
    st.write("History is empty.")
