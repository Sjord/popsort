# PopSort: Sort Ubuntu Packages by Popularity

When searching for software via `apt-cache`, you are often presented with a long list of competing packages. **PopSort** helps you decide which one to use by sorting those search results based on the official Ubuntu/Debian Popularity Contest (popcon) data.

## Use Case

If you search for a generic tool, like a Twitter client:
```bash
apt-cache search twitter client
```
You get an unsorted list of various clients. PopSort allows you to pipe that output into a script that reorders them, placing the most widely used (and likely most stable/feature-rich) packages at the top.

## How it Works

The script utilizes the **Popularity Contest** data. Users who install the `popcon` package periodically submit their installed package lists to Ubuntu. This data is aggregated into a file called `by_inst`, which ranks packages by the number of installations.

PopSort reads this rank data and applies it to your local search results.

## Installation & Setup

1.  **Download the script**: Save the provided Python code as `popsort.py`.
2.  **Download the data file**: You must have the latest popularity data in the same directory.
    * Download it from: [http://popcon.ubuntu.com/by_inst](http://popcon.ubuntu.com/by_inst)
3.  **Make the script executable**:
    ```bash
    chmod +x popsort.py
    ```

## Usage

Pipe the output of any `apt-cache search` command into `popsort.py`:

```bash
apt-cache search twitter client | ./popsort.py
```

### Result
The output will be the same list of packages, but reordered from the most popular to the least popular. Packages not found in the popularity list will be moved to the end.

## Requirements
* Python 2.x
* A local copy of the `by_inst` file from the Ubuntu Popularity Contest website.

---

> **Note:** This script expects the `by_inst` file to be present in the working directory to function.
