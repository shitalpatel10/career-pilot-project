from ats.ats import ats
from mock.mock_interview import mock
from rag.rag_imple import rag
choice = input("Please enter your choice: ")

if choice == "1":
    ats()
elif choice=="2":
    mock()
else:
    rag()