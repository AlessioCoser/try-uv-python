from src.quote import Quote


class QuotesRepository:
    def get_all_quotes(self) -> list[Quote]:
        return self._quotes_data

    _quotes_data: list[Quote] = [
        Quote(
            text="Individuals and interactions over processes and tools.",
            reference="https://agilemanifesto.org/",
        ),
        Quote(
            text="Working software over comprehensive documentation.",
            reference="https://agilemanifesto.org/",
        ),
        Quote(
            text="Customer collaboration over contract negotiation.",
            reference="https://agilemanifesto.org/",
        ),
        Quote(
            text="Responding to change over following a plan",
            reference="https://agilemanifesto.org/",
        ),
        Quote(
            text="Our highest priority is to satisfy the customer through early and continuous delivery of valuable software.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Welcome changing requirements, even late in development. Agile processes harness change for the customer's competitive advantage.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Deliver working software frequently, from a couple of weeks to a couple of months, with a preference to the shorter timescale.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Business people and developers must work together daily throughout the project.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Build projects around motivated individuals. Give them the environment and support they need, and trust them to get the job done.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="The most efficient and effective method of conveying information to and within a development team is face-to-face conversation.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Working software is the primary measure of progress.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Agile processes promote sustainable development. The sponsors, developers, and users should be able to maintain a constant pace indefinitely.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Continuous attention to technical excellence and good design enhances agility.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="Simplicity--the art of maximizing the amount of work not done--is essential.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="The best architectures, requirements, and designs emerge from self-organizing teams.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="At regular intervals, the team reflects on how to become more effective, then tunes and adjusts its behavior accordingly.",
            reference="https://agilemanifesto.org/principles.html",
        ),
        Quote(
            text="YAGNI: You Ain't Gonna Need It.",
            reference="https://martinfowler.com/bliki/Yagni.html",
        ),
        Quote(
            text="KISS: Keep It Simple, Stupid.",
            reference="https://en.wikipedia.org/wiki/KISS_principle",
        ),
        Quote(
            text="DRY: Don't Repeat Yourself.",
            reference="https://en.wikipedia.org/wiki/Don%27t_repeat_yourself",
        ),
        Quote(
            text="SOLID principles are the foundation of good design.",
            reference="https://www.fil.univ-lille.fr/~routier/enseignement/licence/coo/cours/Principles_and_Patterns.pdf",
        ),
        Quote(
            text="Favor object composition over class inheritance.",
            reference="https://www.oreilly.com/library/view/design-patterns-elements/0201633612/",
        ),
        Quote(
            text="Explicit is better than implicit.",
            reference="https://peps.python.org/pep-0020/",
        ),
        Quote(
            text="Did you remember to write the test first?",
            reference="http://www.extremeprogramming.org/rules/testfirst.html",
        ),
        Quote(
            text="Pair programming is the single most effective practice for producing high-quality code.",
            reference="https://www.goodreads.com/book/show/10284614-the-clean-coder",
        ),
        Quote(
            text="I'm not a great programmer; I'm just a good programmer with great habits.",
            reference="https://wikiquote.org/wiki/Kent_Beck",
        ),
        Quote(
            text="What is the simplest thing that could possibly work?",
            reference="https://wikiquote.org/wiki/Kent_Beck",
        ),
        Quote(
            text="Make it work, make it right, make it fast.",
            reference="https://wikiquote.org/wiki/Kent_Beck",
        ),
        Quote(
            text="Optimism is an occupational hazard of programming: feedback is the treatment.",
            reference="https://wikiquote.org/wiki/Kent_Beck",
        ),
        Quote(
            text="If it hurts, do it more often.",
            reference="https://wikiquote.org/wiki/Kent_Beck",
        ),
        Quote(
            text="Indeed, the ratio of time spent reading versus writing is well over 10 to 1.",
            reference="https://cleancoders.com/",
        ),
        Quote(
            text="Any fool can write code that a computer can understand. Good programmers write code that humans can understand.",
            reference="https://martinfowler.com/",
        ),
        Quote(
            text="Refactoring is a disciplined technique for restructuring an existing body of code.",
            reference="https://martinfowler.com/books/refactoring.html",
        ),
        Quote(
            text="When you feel the need to write a comment, first try to refactor the code so that any comment becomes superfluous.",
            reference="https://martinfowler.com/",
        ),
        Quote(
            text="Optimize for flow, not for resource utilization.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Pull, don't push.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Limit work in progress.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Make work visible.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Reduce batch size.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Shorten feedback loops.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Build quality in.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
        Quote(
            text="Defer commitment until the last responsible moment.",
            reference="https://en.wikipedia.org/wiki/Lean_software_development",
        ),
    ]
