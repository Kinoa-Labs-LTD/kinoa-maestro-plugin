# Kinoa - Maestro

Kinoa - Maestro is the Claude plugin for teams that run LiveOps with [Kinoa](https://kinoa.io). It works in Claude
chat and in Cowork. You describe the task in your own words, and Maestro sends it to the right role: texts for push
and in-app messages, translations, changes to your Kinoa setup, analytics, and checks of what a player gets.

Maestro shows a preview and asks for your approval when a change affects live items or several items, or cannot be
undone.

## Install

1. In Claude, open **Plugins** in the sidebar. If you do not see it, open **Customize**, then **Plugins**.
2. Select **Add marketplace** (it can be under **Add**) and enter `Kinoa-Labs-LTD/kinoa-maestro-plugin`.
3. Find **Kinoa** in the list of plugins and install it.
4. Connect Kinoa (see below).
5. Start a new chat and describe what you need, for example "write a push message about the weekend sale".

On a Team or Enterprise plan, your organization can limit who adds plugins. If you do not see **Add marketplace**, ask
your organization administrator (Owner).

## Connect Kinoa

Maestro works through the Kinoa connector. If you already have it, keep it on.

- **Free, Pro or Max plan:** the connector is installed automatically with the plugin. If Claude asks you to sign in to
  Kinoa, sign in. If Kinoa is not connected, open the plugin, then **Connectors**, and connect it there.
- **Team or Enterprise plan:** your organization administrator (Owner) must install the connector in **Organization
  settings > Connectors**, with the URL `https://kinoamcp.kinoa.io/mcp`. Then each member signs in with their own
  account.

## Update

On the **Plugins** page, select **Check for updates** for the `maestro` marketplace, then start a new chat. You can also
turn on **Sync automatically** there.

## Release notes

Every release has notes that say what is new: see
[Releases](https://github.com/Kinoa-Labs-LTD/kinoa-maestro-plugin/releases). The same notes are in the
[release-notes](release-notes) folder as PDF files.

## Help

Questions and problems: write to your Kinoa contact.
