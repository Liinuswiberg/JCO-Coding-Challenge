# json module for the data parameter
# Could do without, but easier this way.
import html
import json


# Render function. Expects two parameters (not optional)
# I forgot how to do comments in python, I tried "//" and got exceptions :(
def render(template: str, data_raw: str):
    data = json.loads(data_raw)

    dirty_template = template

    # We need to check the "programmatical" handlebars first
    while True:
        # First part is duplicate from normal method.
        start_opening = dirty_template.find("{%")
        start_closening = dirty_template.find("%}")
        if start_opening == -1 or start_closening == -1:
            break

        handlebar = dirty_template[start_opening + 2 : start_closening].strip()

        # Store what statement type it is (we just need two types for now)
        statementIf = handlebar.startswith("if ")
        statement = "if" if statementIf else "for"
        statementValue = handlebar[len(statement) + 1 :].strip()

        # Now we need to get the "closening" of this handlebar.
        # Since these ones can be "nested", we need to take depth into account.
        search_index = start_closening + 1
        depth = 0

        while True:
            end_opening = dirty_template.find("{%", search_index)
            end_closening = dirty_template.find("%}", search_index)
            if end_opening == -1 or end_closening == -1:
                break

            end_handlebar = dirty_template[end_opening + 2 : end_closening].strip()

            # If statement is same one as we are looking for, we need to increase depth counter.
            if end_handlebar.startswith(statement):
                depth = depth + 1

            # If a end is found, its only our end if depth is 0
            if end_handlebar.startswith("end" + statement):
                if depth == 0:
                    break
                else:
                    # Decrement depth and change search index
                    depth = depth - 1
                    search_index = end_closening + 1

        # This is where magic happens
        match statement:
            case "if":
                result = evaluate_variable(statementValue, data)
                if result:
                    # everything within statement should be retained
                    # We remove the {% endif %} first due to the way in which we are doing it (due to nesting possibility)
                    dirty_template = (
                        dirty_template[:end_opening]
                        + dirty_template[end_closening + 2 :]
                    )
                    dirty_template = dirty_template.replace(
                        dirty_template[start_opening : start_closening + 2], "", 1
                    )
                else:
                    # Burn it all.
                    dirty_template = dirty_template.replace(
                        dirty_template[start_opening : end_closening + 2], "", 1
                    )
            case "for":
                # Remove multiple spaces, and then split by space.
                statementValue = " ".join(statementValue.split()).split(" ")
                # I am assuming we should only have 3 values in this dict, if we have more, we cooked'
                if len(statementValue) != 3:
                    dirty_template = dirty_template.replace(
                        dirty_template[start_opening : end_closening + 2], "", 1
                    )
                    break

                # The result that has compounded after all loops
                compoundResult = ""

                loopString = dirty_template[start_closening + 2 : end_opening]
                loopValue = evaluate_variable(statementValue[2], data)
                dirty_data = data.copy()

                # Build the compound string
                for x in loopValue:
                    # If key already exists, then this key takes precedence within loop
                    dirty_data[statementValue[0]] = x
                    compoundResult += replace_values(loopString, dirty_data)

                # Replace the loop syntax with the compound string.
                dirty_template = dirty_template.replace(
                    dirty_template[start_opening : end_closening + 2], compoundResult, 1
                )

    return replace_values(dirty_template, data)


# Helper functions


def replace_values(template, data):

    dirty_template = template

    # Vacuum out the normal handlebars.
    while True:
        # Find first handlebar
        opening = dirty_template.find("{{")
        closening = dirty_template.find("}}")
        if opening == -1 or closening == -1:
            break

        # This is where the magic happens.
        handlebar = dirty_template[opening + 2 : closening].strip()

        # Splices the handlebar from the filter (if there is one)
        laying_down_the_pipe = handlebar.find("|")
        filter = None
        if laying_down_the_pipe != -1:
            filter = handlebar[laying_down_the_pipe + 1 :].strip()
            handlebar = handlebar[:laying_down_the_pipe].strip()

        # This will be what we replace stuff with
        result = ""

        # Evaluate the value
        result = evaluate_variable(handlebar, data)

        # Basic filter match, could be done better, but I just want quick & easy for now
        dirty_filter = filter

        if filter != None:
            dirty_filter = filter

            if filter.find(":") != -1:
                dirty_filter = filter[: filter.find(":")]

            match dirty_filter:
                case "upper":
                    result = result.upper()
                case "lower":
                    result = result.lower()
                case "default":
                    if len(result) == 0:
                        # Remove the string literal
                        defaultValue = filter[filter.find(":") :][2:]
                        defaultValue = defaultValue[: len(defaultValue) - 1]
                        result = defaultValue

        # HTML escape unless raw
        if filter != "raw":
            result = html.escape(result)

        dirty_template = dirty_template.replace(
            dirty_template[opening : closening + 2], result, 1
        )

    return dirty_template


def evaluate_variable(handlebar, data):
    # If object access, will have multiples ones, if not, only 1 value in list
    handlebars = handlebar.split(".")

    # Create duplicate, which we replace to "limit" context when accessing attributes
    dirty_data = data.copy()

    # For loop incase object attributes are accessed
    for x in handlebars:
        if x in dirty_data:
            dirty_data = dirty_data[x]
        else:
            dirty_data = ""

    return dirty_data


x = 'Hi {% if user.name %} skibidi name here {{ user.name | upper }}{% endif %}, you have {{ count | default:"0" }} new {{ thing }}. {% for x in loop %}Loopvalue: {{ x }} test {{ user.name }} {% endfor %}'
y = '{"user": {"name": "Ada"}, "thing": "<b>messages</b>", "loop": ["loop1", "onvdbojk", "random value", "test"]}'

print(render(x, y))
