import streamlit as st

# ---------------- Doubly Linked List Data Structure ----------------

class Node:
    def __init__(self, page: str):
        self.page = page
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self):
        # 这里只保存 current，通过 prev/next 找到整条链
        self.current = None

    def visit(self, page: str):
        """访问新页面：current 之后的 forward 历史会被丢弃"""
        new_node = Node(page)

        if self.current is None:
            self.current = new_node
            return

        # 切断 current 之后的历史
        self.current.next = None

        # 把新节点接在 current 后面
        new_node.prev = self.current
        self.current.next = new_node
        self.current = new_node

    def back(self):
        if self.current and self.current.prev:
            self.current = self.current.prev

    def forward(self):
        if self.current and self.current.next:
            self.current = self.current.next

    def delete(self, node: Node):
        """
        从双向链表中删除给定的 node。
        只改它前后两个节点的指针，属于 O(1) 操作。
        """
        if node is None:
            return

        # 如果删的是 current，需要让 current 落到一个合理的位置
        if node is self.current:
            if node.next:
                self.current = node.next
            elif node.prev:
                self.current = node.prev
            else:
                self.current = None  # 链表被删空

        # 改前后指针，绕过该节点
        if node.prev:
            node.prev.next = node.next
        if node.next:
            node.next.prev = node.prev

    def get_history_nodes(self):
        """从 head 遍历到 tail，返回所有节点对象的列表"""
        node = self.current
        # 先回到 head
        while node and node.prev:
            node = node.prev

        nodes = []
        while node:
            nodes.append(node)
            node = node.next
        return nodes


# ---------------- Streamlit UI ----------------

st.title("Browser History Demo (Doubly Linked List)")
st.caption("Visit pages, move Back/Forward, and delete any node in the history.")

# 在 session_state 中保存 BrowserHistory
if "browser" not in st.session_state:
    st.session_state.browser = BrowserHistory()

browser: BrowserHistory = st.session_state.browser

# 1. 访问新页面
page = st.text_input("Enter a page name (e.g. home, youtube, search):")
if st.button("Visit"):
    if page.strip():
        browser.visit(page.strip())
        # 清空输入框
        st.session_state["page"] = ""

# 2. Back / Forward
col1, col2 = st.columns(2)
with col1:
    st.button("⬅ Back", on_click=browser.back)
with col2:
    st.button("Forward ➡", on_click=browser.forward)

# 3. 当前页面
st.subheader("Current page")
if browser.current:
    st.success(f"📍 {browser.current.page}")
else:
    st.info("No pages visited yet.")

# 4. 历史记录 + 选择要删除的节点
st.subheader("History (Doubly Linked List View)")
nodes = browser.get_history_nodes()

if not nodes:
    st.write("History is empty.")
else:
    # 展示链表结构
    dll_str = ""
    for node in nodes:
        label = node.page
        if node is browser.current:
            label = f"[{label}]"
        dll_str += label + "  <->  "
    dll_str += "None"
    st.code(dll_str)

    # 下拉框：选择要删除的节点（用索引区分，避免重复名字冲突）
    options = [f"{i+1}. {node.page}" for i, node in enumerate(nodes)]
    selected_idx = st.selectbox(
        "Select a node to delete from history:",
        options=range(len(options)),
        format_func=lambda i: options[i],
    )

    if st.button("Delete selected node"):
        node_to_delete = nodes[selected_idx]
        browser.delete(node_to_delete)
        st.rerun()
