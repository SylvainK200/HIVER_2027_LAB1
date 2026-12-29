class UsernameValidator:

    def is_valid(self, username: str) -> bool:

        if username is None or len(username) < 5 or len(username) > 15:
            return False

        if not username[0].isalpha():
            return False

        has_letter = False
        has_digit = False

        for i in range(len(username)):

            char = username[i]

            if char.isalpha():
                has_letter = True

            elif char.isdigit():
                has_digit = True

            elif char == '_':
                if i > 0 and username[i - 1] == '_':
                    return False

            else:
                return False

        return has_letter and has_digit