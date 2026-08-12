def summarize_events(text):

    lines=text.split("\n")

    summary=""

    for line in lines:

        if line.strip():

            summary+="• "+line+"\n"

    return summary