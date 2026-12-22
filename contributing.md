# Contributing

Thanks for choosing to contribute!

The following are a set of guidelines to follow when contributing to this project.

## Code Of Conduct

This project adheres to the Adobe [code of conduct](code-of-conduct.md). By participating,
you are expected to uphold this code. Please report unacceptable behavior to
[Grp-opensourceoffice@adobe.com](mailto:Grp-opensourceoffice@adobe.com).

## Contributor Guide Documentation

See the [Contributor Guide](https://experienceleague.adobe.com/docs/contributor/contributor-guide/introduction.html).

## Have A Question?

Start by filing an issue. The existing committers on this project work to reach
consensus around project direction and issue solutions within issue threads
(when appropriate).

## Contributor License Agreement

All third-party contributions to this project must be accompanied by a signed contributor
license agreement. This gives Adobe permission to redistribute your contributions
as part of the project. [Sign our CLA](http://opensource.adobe.com/cla.html). You
only need to submit an Adobe CLA one time, so if you have submitted one previously,
you are good to go!

## Code Reviews

All submissions should come in the form of pull requests and need to be reviewed
by project committers. Read [GitHub's pull request documentation](https://help.github.com/articles/about-pull-requests/)
for more information on sending pull requests.

## Numbered-list introductions

Before a numbered list, add a context-specific sentence explaining the purpose of
the steps, for example: "To create a journey, follow these steps:" For a numbered
overview or checklist, introduce the process or checks instead of implying that
the reader must perform a procedure. Keep existing introductions that already
provide this context. This requirement does not apply to bulleted lists.

Run `python3 scripts/check-list-intros.py` before submitting changes. This
read-only check flags numbered lists that open a section, tab, or expandable
block without introductory prose, including lists after callouts or images.
Review the wording and lists elsewhere in the article manually. Code fences,
HTML comments, and YAML front matter are ignored. Run the checker's tests with
`python3 -m unittest discover -s scripts -p 'test_*.py'`. Both commands run in CI
and require only Python 3.9 or later, with no additional packages.

<!--
Lastly, please follow the [pull request template](PULL_REQUEST_TEMPLATE.md) when
submitting a pull request!
-->

## From Contributor To Committer

We love contributions from our community! If you'd like to go a step beyond contributor
and become a committer with full write access and a say in the project, you must
be invited to the project. The existing committers employ an internal nomination
process that must reach lazy consensus (silence is approval) before invitations
are issued. If you feel you are qualified and want to get more deeply involved,
feel free to reach out to existing committers to have a conversation about that.

## Security Issues

Security issues shouldn't be reported on this issue tracker. Instead, [file an issue to our security experts](https://helpx.adobe.com/security/alertus.html)
