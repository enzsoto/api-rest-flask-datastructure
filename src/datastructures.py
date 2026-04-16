
"""
update this file to implement the following already declared methods:
- add_member: Should add a member to the self._members list
- delete_member: Should delete a member from the self._members list
- update_member: Should update a member from the self._members list
- get_member: Should return a member from the self._members list
"""
from random import randint

class FamilyStructure:
    def __init__(self, last_name):
        self.last_name = last_name

        # example list of members
        self._members = [{
            "id": 1,
            "age": 33,
            "first_name": "John Jackson",
            "lucky_numbers": [7, 13, 22]
        },
        {
            "id": 2,
            "age": 35,
            "first_name": "Jane Jackson",
            "lucky_numbers": [10, 14, 3]},
        {
            "id": 3,
            "age": 5,
            "first_name": "Jimmy Jackson",
            "lucky_numbers": [1]
        }]

    # read-only: Use this method to generate random members ID's when adding members into the list
    def _generateId(self):
        return randint(0, 99999999)

    def add_member(self, member):
        self._members.append(member)
        return 'Miembro Jackson agregado'

    def delete_member(self, id):
        newMembers = list(filter(lambda item: item["id"] != id, self._members))
        if newMembers:
            self._members = newMembers
            return True
        
        return False

    def get_member(self, id):
        member = list(filter(lambda item: item["id"] == id, self._members))
        return member[0]

    # this method is done, it returns a list with all the family members
    def get_all_members(self):
        return self._members
