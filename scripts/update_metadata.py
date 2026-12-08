import calendar
import os
import re
from datetime import datetime
import dateutil.parser
from pathlib import Path

import bibtexparser
from bibtexparser.bibdatabase import BibDatabase
from bibtexparser.bparser import BibTexParser
from bibtexparser.bwriter import BibTexWriter
from bibtexparser.customization import convert_to_unicode

from academic.generate_markdown import GenerateMarkdown
from academic.publication_type import PUB_TYPES_BIBTEX_TO_CSL

import os
import glob

def getDateTimeFromISO8601String(s, full=False):
    d = dateutil.parser.parse(s)
    if not full:
        d = d.date()
    return d
def import_bibtex(
    bibtex, pub_dir="publication", featured=False, overwrite=False, normalize=False, dry_run=False, verbose=False
):

    # 1- getting all citekeys
    keys = []
    # 1- Load BibTeX file for parsing.
    from academic.cli import log
    from academic.utils import AcademicError

    # Check BibTeX file exists.
    if not Path(bibtex).is_file():
        err = "Please check the path to your BibTeX file and re-run"
        log.error(err)
        raise AcademicError(err)

    # Load BibTeX file for parsing.
    with open(bibtex, "r", encoding="utf-8") as bibtex_file:
        parser = BibTexParser(common_strings=True)
        parser.customization = convert_to_unicode
        parser.ignore_nonstandard_types = False
        bib_database = bibtexparser.load(bibtex_file, parser=parser)
        for entry in bib_database.entries:
            #parse_bibtex_entry(entry, pub_dir=pub_dir, featured=featured, overwrite=overwrite, normalize=normalize)
            keys.append(entry['ID'])
            
    # 2- making a dictionary to slugify
    dico = {}
    for key in keys:
        dico[slugify(key)] = key
    # 4- updating metadata with bibtex

    import yaml

    for file_path in glob.glob(f"{pub_dir}/**/index.md"):
        new_key = file_path.split(f'{pub_dir}/')[-1].split('/index.md')[0]
        if not new_key in ['___template___',  'person-re-id', 'template']:
            with open(file_path, 'r', encoding='utf-8') as source_file:
                page = source_file.read() + '\n'
            # only split on delimiter lines: abstracts use LaTeX em-dashes (---)
            metadata = re.split(r'^---$', page, maxsplit=2, flags=re.M)
            # print(metadata)
            parsed_yaml = yaml.load(metadata[1], Loader=yaml.FullLoader)

            #print('new_key =', new_key, 'dico[new_key]', dico[new_key])
            old_key = dico[new_key]
            #print('new_key =', new_key, 'dico[new_key]', dico[new_key])
            entry = bib_database.entries_dict[old_key]
            #bib_database.get_entry_dict()[old_key]
            bundle_path = f"{pub_dir}/{slugify(entry['ID'])}"

            #  old_cite_path = os.path.join(bundle_path, f"{slugify(entry['ID'])}.bib")
            cite_path = os.path.join(bundle_path, "cite.bib")
            # import os
            # os.rename(old_cite_path, cite_path)
            # Save citation file.
            if verbose:
                print(f'Saving citation to {cite_path}')
            db = BibDatabase()
            db.entries = [entry]
            writer = BibTexWriter()
            with open(cite_path, 'w', encoding='utf-8') as f:
                f.write(writer.write(db))

            if verbose:
                print('input', old_key, ' -> output', new_key)

            # Prepare yaml front matter for Markdown file.
            parsed_yaml['title'] = clean_bibtex_str(entry["title"])

            if "subtitle" in entry:
                parsed_yaml["subtitle"] = clean_bibtex_str(entry["subtitle"])
            if 'date' in entry:
                date_str = clean_bibtex_str(entry["date"])
            else:
                date_str = clean_bibtex_str(entry["year"])
            # print('len(date_str)', len(date_str))
            if len(date_str) == 4:
                # the date is just the year, so we guess from the rest of the information...
                if 'month' in entry:
                    print(date_str, entry['month'])
                    date_str = f"{date_str}-{month2number(entry['month'])}-01"
                else:
                    date_str = f"{date_str}-01-01"
            parsed_yaml['date'] = getDateTimeFromISO8601String(date_str)

            # if False:
            #     # Time stamping the entry to be published today
            #     if not 'publishDate' in parsed_yaml.keys():
            #         today = datetime.now().date().isoformat()  # [2:]
            #         parsed_yaml['publishDate'] = today
            # else:
            #     if 'publishDate' in parsed_yaml.keys():
            #         parsed_yaml.pop('publishDate')

            authors = None
            if "author" in entry:
                authors = entry["author"]
            elif "editor" in entry:
                authors = entry["editor"]

            if authors:
                authors = clean_bibtex_authors([i.strip() for i in authors.replace("\n", " ").split(" and ")])
                parsed_yaml["authors"] = authors
            for this_key in ['abstract', 'summary']:
                if this_key in entry:
                    parsed_yaml[this_key] = clean_bibtex_str(entry[this_key])
                else:
                    parsed_yaml.pop(this_key, None)

            #frontmatter.append(f'featured = {str(featured).lower()}')
            links = []

            if type == 'talks':
                # if 'time_start' in entry:
                #     parsed_yaml['date'] = getDateTimeFromISO8601String(clean_bibtex_str(entry["time_start"]))
                # else:
                #     parsed_yaml['date'] = getDateTimeFromISO8601String(clean_bibtex_str(entry["ID"][:10]))
                #     # parsed_yaml['date'] = getDateTimeFromISO8601String('1973-02-23')

                for url_key in ['event_url']:
                    if url_key in entry:
                        sane_url = clean_bibtex_str(entry[url_key])
                        print(">>>>>", url_key, sane_url)
                        if url_key=='event_url':
                            url_type = "Conference"
                        # else:
                        #     url_type = "location"
                        
                        links += [{"name": url_type, "url": sane_url}]

                if 'booktitle' in entry:
                    parsed_yaml['event'] = f'{clean_bibtex_str(entry["booktitle"])}'

                if 'time_start' in entry:
                    time_start = clean_bibtex_str(entry["time_start"])
                    # a bare day stays a date instead of becoming midnight
                    parsed_yaml['time_start'] = getDateTimeFromISO8601String(time_start, full=len(time_start) > 10)
                    parsed_yaml['date'] = parsed_yaml['time_start']  # overwrite date
                    # HACK to show the entry = Scheduled page publish date.

                else:
                    #parsed_yaml['time_start'] = getDateTimeFromISO8601String(clean_bibtex_str(entry["ID"][:10]))
                    parsed_yaml['date'] = getDateTimeFromISO8601String(clean_bibtex_str(entry["ID"][:10]))

                #parsed_yaml['publishDate'] = today #str(parsed_yaml['date'])[:4] + '-01-01' # overwrite date
                # remove obsolete entry:
                parsed_yaml.pop("time_start", None)
                parsed_yaml.pop("time_end", None)

            elif type == 'publications':

                # Convert Bibtex publication type to the universal CSL standard, defaulting to `manuscript`
                default_csl_type = "manuscript"
                pub_type = PUB_TYPES_BIBTEX_TO_CSL.get(entry["ENTRYTYPE"], default_csl_type)
                parsed_yaml["publication_types"] = [pub_type]

                # Publication name.
                # This field is Markdown formatted, wrapping the publication name in `*` for italics
                if "booktitle" in entry:
                    publication = "*" + clean_bibtex_str(entry["booktitle"]) + "*"
                elif "journal" in entry:
                    publication = "*" + clean_bibtex_str(entry["journal"]) + "*"
                elif "journaltitle" in entry:  # biblatex name of `journal`
                    publication = "*" + clean_bibtex_str(entry["journaltitle"]) + "*"
                elif "publisher" in entry:
                    publication = "*" + clean_bibtex_str(entry["publisher"]) + "*"
                else:
                    publication = ""
                # an entry without a venue gets no `publication` key, rather than `publication: ''`
                if publication:
                    parsed_yaml["publication"] = publication
                else:
                    parsed_yaml.pop("publication", None)

            if 'keywords' in entry:
                parsed_yaml['tags'] = clean_bibtex_tags(entry["keywords"], normalize)

            for this_key in ['grants', 'projects']:
                if this_key in entry:
                    # parsed_yaml['projects'] = []
                    parsed_yaml[this_key] = clean_bibtex_tags(entry[this_key], normalize)
                    if verbose:
                        print(parsed_yaml[this_key])
                    # print(parsed_yaml['projects'])

            for url_key in entry.keys():
                if is_link_key(url_key):
                    sane_url = clean_bibtex_str(entry[url_key])
                    print(">>>>>", url_key, sane_url)
                    url_type = link_name(url_key, sane_url)

                    try:
                        parsed_yaml.pop(url_key)
                    except:
                        pass

                    links += [{"name": url_type, "url": sane_url}]

            if links:
                parsed_yaml["links"] = links
            

            # TODO add url = {https://laurentperrinet.github.io/publication/perrinet-23-icann/}, for each publication
	
            # TODO : add all url_press

            if entry['ID'] == 'Grimaldi22polychronies': 
                print(50*'==')
                print(50*'==')
                print(entry.keys(), entry, links)
                print(50*'==')
                print(50*'==')
                # caca    
            # else:
            #     print(entry['ID'])            

            if 'doi' in entry:
                parsed_yaml['doi'] = f'{entry["doi"]}'

            # try:
            #     _ = parsed_yaml.pop('url_pdf')
            # except:
            #     pass

            # try:
            #     _ = parsed_yaml.pop('url_preprint')
            # except:
            #     pass

            # keep the page's key order so that a sync only shows real changes
            metadata[1] = yaml.dump(parsed_yaml, encoding=('utf-8'), allow_unicode=True, sort_keys=False)
            metadata[1] = metadata[1].decode('utf-8')

            # Save Markdown file.
            try:
                log.info(f"Saving Markdown to '{file_path}'")
                # metadata[2] starts with the end of the closing '---' line, so the body is kept verbatim
                page = (metadata[0] + '---\n' + metadata[1] + '---' + metadata[2]).strip('\n')
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(page + '\n')
            except IOError:
                log.error("Could not save file.")
# button labels that `capitalize()` cannot produce; any other `url_<name>` key is shown as `Name`
LINK_NAMES = {
    'url': 'URL', 'hal': 'HAL', 'arxiv': 'arXiv', 'biorxiv': 'bioRxiv', 'pdf': 'PDF',
    'event': 'Conference', 'linkedin': 'LinkedIn', 'youtube': 'YouTube', 'ieee': 'IEEE',
    'fens': 'FENS', 'main': 'MAIN', 'toutpublic': 'Tout public!', 'location': 'location',
}
def is_link_key(key):
    return key in ('url', 'preprint') or key.startswith('url_')
def link_name(key, url):
    """Button label for a bib URL field; a trailing digit (`url_press2`) allows several links with the same label."""
    if key.startswith('url_'):
        token = key[4:].lower().rstrip('0123456789')
        return LINK_NAMES.get(token, token.capitalize())
    if url[-4:] == '.pdf':
        return 'PDF'
    if key == 'preprint':
        for host, name in (('arxiv', 'arXiv'), ('hal', 'HAL'), ('biorxiv', 'bioRxiv')):
            if host in url:
                return name
        return 'Preprint'
    return 'URL'
def slugify(s, lower=True):
    bad_symbols = (".", "_", ":")  # Symbols to replace with hyphen delimiter.
    delimiter = "-"
    good_symbols = (delimiter,)  # Symbols to keep.
    for r in bad_symbols:
        s = s.replace(r, delimiter)

    s = re.sub(r"(\D+)(\d+)", r"\1\-\2", s)  # Delimit non-number, number.
    s = re.sub(r"(\d+)(\D+)", r"\1\-\2", s)  # Delimit number, non-number.
    s = re.sub(r"((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))", r"\-\1", s)  # Delimit camelcase.
    s = "".join(c for c in s if c.isalnum() or c in good_symbols).strip()  # Strip non-alphanumeric and non-hyphen.
    s = re.sub("-{2,}", "-", s)  # Remove consecutive hyphens.

    if lower:
        s = s.lower()
    return s
def clean_bibtex_authors(author_str):
    """Convert author names to `firstname(s) lastname` format."""
    authors = []
    for s in author_str:
        s = s.strip()
        if len(s) < 1:
            continue

        if "," in s:
            split_names = s.split(",", 1)
            last_name = split_names[0].strip()
            first_names = [i.strip() for i in split_names[1].split()]
        else:
            split_names = s.split()
            last_name = split_names.pop()
            first_names = [i.replace(".", ". ").strip() for i in split_names]

        if last_name in ["jnr", "jr", "junior"]:
            last_name = first_names.pop()

        for item in first_names:
            if item in ["ben", "van", "der", "de", "la", "le"]:
                last_name = first_names.pop() + " " + last_name

        authors.append(" ".join(first_names) + " " + last_name)

    return authors
# Inline math (rendered by the site's math support) and URLs are copied verbatim.
VERBATIM = re.compile(r'(\$[^$]*\$|https?://\S+)')
# Degrees typed in math mode, as in `20$\,^∘$` or `20$^{\circ}$`.
DEGREE = re.compile(r'\$(?:\\,)?\s*\^\{?(?:∘|\\circ)\}?\$')


def clean_bibtex_str(s):
    """Turn a BibTeX field (already through `convert_to_unicode`) into Markdown text.

    The result is stored in YAML front matter by `yaml.dump`, which does its own quoting,
    so quotes are not escaped here.

    Args:
        s (str): BibTeX field value, possibly with LaTeX markup.

    Returns:
        str: one-line Markdown text. Outside inline math and URLs, `\\emph{x}`/`\\textit{x}`/`{\\em x}`
        become `*x*`, `\\textbf{x}`/`{\\bf x}` become `**x**`, `---`/`--` become em/en dashes and `~` a
        no-break space; remaining backslashes and braces are dropped. Inline math is kept, except
        `$<$`, `$>$` and degrees, which become plain characters.
    """
    s = s.replace("\t", " ").replace("\n", " ").replace("\r", "")
    s = s.replace("$<$", "<").replace("$>$", ">")
    s = DEGREE.sub("°", s)
    parts = VERBATIM.split(s)
    # split() with one capturing group alternates text (even indices) and verbatim chunks (odd)
    for i in range(0, len(parts), 2):
        t = parts[i]
        t = re.sub(r'\\(?:emph|textit)\{([^{}]*)\}', r'*\1*', t)
        t = re.sub(r'\{\\(?:em|it)\s+([^{}]*)\}', r'*\1*', t)
        t = re.sub(r'\\textbf\{([^{}]*)\}', r'**\1**', t)
        t = re.sub(r'\{\\bf\s+([^{}]*)\}', r'**\1**', t)
        t = t.replace("---", "—").replace("--", "–")
        t = t.replace("~", "\u00a0")
        t = t.replace("\\%", "%").replace("\\&", "&").replace("\\_", "_")
        t = t.replace("\\", "").replace("{", "").replace("}", "")
        parts[i] = t
    return "".join(parts)
def clean_bibtex_tags(s, normalize=False):
    """Clean BibTeX keywords and convert to TOML tags"""

    tags = clean_bibtex_str(s).split(",")
    tags = [tag.strip() for tag in tags]

    if normalize:
        tags = [tag.lower().capitalize() for tag in tags]

    return tags
def month2number(month):
    """Convert BibTeX or BibLateX month to numeric"""
    from academic.cli import log

    if len(month) <= 2:  # Assume a 1 or 2 digit numeric month has been given.
        return month.zfill(2)
    else:  # Assume a textual month has been given.
        month_abbr = month.strip()[:3].title()
        try:
            return str(list(calendar.month_abbr).index(month_abbr)).zfill(2)
        except ValueError:
            log.error("Please update the entry with a valid month.")
# guarded so that tests can import the helpers without rewriting every page
if __name__ == "__main__":
    for type, pub_dir in zip(['talks', 'publications'],
                             ['../content/talk', '../content/publication']):
        bibtex = f'../../perrinet_curriculum-vitae.tex/LaurentPerrinet_{type}.bib'
        import_bibtex(bibtex, pub_dir, overwrite=True, verbose=True)
