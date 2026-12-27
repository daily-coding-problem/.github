<img src="https://raw.githubusercontent.com/daily-coding-problem/.github/main/assets/brand/social-preview.png" width="100%" alt="Daily Coding Problem, as a crossword. 1 Down: what you practice. 2 Across: one to solve today. 3 Across: how often. One square is left to fill in.">

Work through one coding interview problem at a time: study plans, tested
solutions and tools that keep practice short.

## Start practicing

<p>
  <a href="https://github.com/daily-coding-problem/neetcode-150"><img src="https://raw.githubusercontent.com/daily-coding-problem/.github/main/assets/brand/covers/neetcode-150.png" width="32%" alt="NeetCode 150: 41 tested solutions, grouped by topic"></a>
  <a href="https://github.com/daily-coding-problem/squidleet"><img src="https://raw.githubusercontent.com/daily-coding-problem/.github/main/assets/brand/covers/squidleet.png" width="32%" alt="SquidLeet: solve problems in your terminal"></a>
  <a href="https://github.com/daily-coding-problem/leetcode-study-plans"><img src="https://raw.githubusercontent.com/daily-coding-problem/.github/main/assets/brand/covers/study-plans.png" width="32%" alt="Study Plans: LeetCode plans, solved in Python"></a>
</p>

| Project | What you can do |
| :--- | :--- |
| [**NeetCode 150**](https://github.com/daily-coding-problem/neetcode-150) | Study 41 tested Python solutions, grouped by topic. |
| [**SquidLeet**](https://github.com/daily-coding-problem/squidleet) | Solve LeetCode problems in your terminal. |
| [**Study Plans**](https://github.com/daily-coding-problem/leetcode-study-plans) | Follow LeetCode’s study plans, solved in Python. |
| [**NeetLeet**](https://github.com/daily-coding-problem/neetleet) | Jump from a LeetCode problem to its NeetCode solution with a Chrome extension. |
| [**Top N Problems**](https://github.com/daily-coding-problem/top-n-most-recently-asked-problems) | Open LeetCode’s most recently asked problems by company, difficulty and time range. |

Try an approach before you read a solution, then compare the two. Come back to
the problem until you can explain it.

## Behind the daily problem

<a href="https://github.com/daily-coding-problem/dcp"><img src="https://raw.githubusercontent.com/daily-coding-problem/.github/main/assets/brand/covers/dcp.png" width="49%" alt="Daily Problem: the whole system on your computer"></a>

[**dcp**](https://github.com/daily-coding-problem/dcp) holds the whole system that sends one
problem a day by email. With [Docker](https://docs.docker.com/get-docker/) it
runs on your computer, without accounts or keys:

```sh
git clone https://github.com/daily-coding-problem/dcp.git
cd dcp
docker compose up --build
```

| Part | What it does |
| :--- | :--- |
| [**Website**](https://github.com/daily-coding-problem/dcp/tree/main/apps/web) | Shows the curriculum and a sample problem, and takes sign-ups. |
| [**Server**](https://github.com/daily-coding-problem/dcp/tree/main/apps/server) | Chooses, writes and sends the daily emails and their solutions. |
| [**Database**](https://github.com/daily-coding-problem/dcp/tree/main/database) | Holds problems, study plans, subscribers and scheduled jobs. |
| [**Importer**](https://github.com/daily-coding-problem/dcp/tree/main/tools/importer) | Brings in problems and study plans from LeetCode. |

## Other tools

| Project | What it does |
| :--- | :--- |
| [**Postfix Mail Server**](https://github.com/daily-coding-problem/postfix-mail-server) | Runs a mail server in Docker for other programs to send through. |
| [**ChatGPT Spring Boot Starter**](https://github.com/daily-coding-problem/chatgpt-springboot-starter) | Adds ChatGPT to a Spring Boot application. |
| [**ChatGPT Scraper**](https://github.com/daily-coding-problem/chatgpt-scraper) | Sends prompts to ChatGPT through a browser. It has a [library](https://github.com/daily-coding-problem/chatgpt-scraper-lib) and an [accounts serializer](https://github.com/daily-coding-problem/accounts-serializer). |

Have a correction or a different approach? Open an issue or pull request in the
project it belongs to.
