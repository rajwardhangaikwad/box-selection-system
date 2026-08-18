# AI Usage

## 1. AI Tool Used

I used ChatGPT as an AI assistance tool during development of this Django assignment.

The AI was used mainly for:

* Understanding the assignment requirements
* Discussing Django project structure
* Understanding model relationships
* Discussing the box-selection algorithm
* Debugging errors
* Understanding Django testing
* Reviewing API behavior
* Preparing documentation structure

I remained responsible for implementing, running, testing, and verifying the project.

---

## 2. Examples of Prompts Used

Some of the prompts/questions I used during development included:

* "Explain this project in Marathi."
* "Start the project step by step from start to end and explain each step and why I have done this."
* Questions about setting up a Django virtual environment and project.
* Questions about creating Django models for Product, Box, Order, and OrderItem.
* Questions about implementing the box-selection service.
* Questions about writing Django test cases.
* Questions about debugging Django test failures.
* Questions about API URL configuration and `NoReverseMatch` errors.
* Questions about preparing the project for GitHub submission.

---

## 3. Output I Accepted

I used AI suggestions for:

* Understanding the relationship between Order and OrderItem.
* Understanding how Product and Box models should represent dimensions and weight.
* Structuring the service layer separately from Django views.
* Understanding how to calculate total order weight.
* Understanding how to compare product and box dimensions.
* Understanding how to select the lowest-cost suitable box.
* Understanding how Django `TestCase` can be used to test the application.
* Diagnosing errors shown in the terminal and Django development server.

I then implemented and tested the functionality in my own project.

---

## 4. Output I Rejected or Modified

I did not blindly accept AI-generated suggestions.

During development, I modified or corrected suggestions when they did not match the actual state of my project.

Examples include:

* Adjusting commands because I was working on Windows Command Prompt rather than a Unix/Linux terminal.
* Correcting the Django project/app setup after name conflicts occurred.
* Correcting test code after commands were accidentally entered directly into Command Prompt instead of Python/Django code.
* Fixing the URL configuration after receiving a `NoReverseMatch` error for `recommend-box`.
* Correcting test indentation after an `IndentationError`.
* Updating API-related tests after the endpoint was configured.
* Verifying all changes by running Django checks and tests.

---

## 5. Mistakes Found During AI-Assisted Development

Several issues were identified during development.

### Django project name conflict

The project directory already contained a `config` directory, so attempting to create the project again produced a module-name conflict.

### Django app name conflict

The `shipping` app had already been created, so running `startapp shipping` again produced a conflict.

### Windows Command Prompt vs Python code

Python statements such as `OrderItem.objects.create(...)` were accidentally entered directly into Command Prompt. Command Prompt could not execute Python statements.

### URL configuration error

Tests initially failed with:

`NoReverseMatch: Reverse for 'recommend-box' not found.`

The URL configuration was then corrected so that the named URL could be reversed by the tests.

### Test indentation error

An `IndentationError` occurred in the test file. The test file was corrected and the tests were run again.

### Root URL 404

Opening `/` returned a Django 404 because no root URL pattern was defined. This was expected because the application currently exposes the admin and recommendation endpoint rather than a homepage.

---

## 6. Verification Process

I verified the final implementation using Django's built-in validation and testing tools.

I ran:

```text
python manage.py check
```

The final result was:

```text
System check identified no issues (0 silenced).
```

I also ran:

```text
python manage.py test
```

The final test run reported:

```text
Found 14 test(s).

Ran 14 tests in 0.198s

OK
```

I also tested the recommendation API using:

```text
/orders/1/recommend-box/
```

The API returned a successful HTTP 200 response.

The final recommendation for the sample order was the Medium Box.

---

## 7. My Responsibility

AI assistance was used as a development and learning aid.

I verified the generated suggestions by:

* Running the Django system check
* Running automated tests
* Testing the recommendation API
* Reviewing error messages
* Correcting implementation issues
* Checking the final project behavior

The final project was tested locally before submission.
