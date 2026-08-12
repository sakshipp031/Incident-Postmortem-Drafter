from agent import (
timeline_parser,
root_cause_investigator,
postmortem_writer
)

def generate_postmortem(text):

    timeline=timeline_parser(text)

    cause=root_cause_investigator(timeline)

    report=postmortem_writer(
        timeline,
        cause
    )

    return {
        "timeline":timeline,
        "cause":cause,
        "report":report
    }