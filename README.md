# EnvForge

Generate a .env.example file with variable names and blank values so teammates can see which settings a project needs.

Requires Python 3.9+ with no extra packages. Run in the folder containing your .env file.

    python env_example.py

For example, PORT=3000 and TOKEN=demo on separate lines produce

    PORT=
    TOKEN=

After reviewing the names, save the output with the following command. This replaces any existing .env.example file.

    python env_example.py > .env.example

Use one KEY=value assignment per line. Blank lines and comments are skipped. The optional export prefix is accepted. Duplicate names appear once in their original order. Multiline values are unsupported. Check names for sensitive information before sharing and keep the original .env private.

Run tests with python -m unittest.
