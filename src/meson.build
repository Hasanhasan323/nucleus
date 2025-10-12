pkgdatadir = get_option('prefix') / get_option('datadir') / meson.project_name()
moduledir = pkgdatadir / 'nucleus'
gnome = import('gnome')

blueprints = custom_target('blueprints',
  input: files(
    'gtk/shortcuts-dialog.blp',
    'window.blp',
    'ui/grid-card.blp',
    'ui/element-info.blp',
    'ui/property-row.blp',
    'ui/property-card.blp',
    'ui/electron-shell-dialog.blp',
  ),
  output: '.',
  command: [find_program('blueprint-compiler'), 'batch-compile', '@OUTPUT@', '@CURRENT_SOURCE_DIR@', '@INPUT@'],
)

gnome.compile_resources('nucleus',
  'nucleus.gresource.xml',
  gresource_bundle: true,
  install: true,
  install_dir: pkgdatadir,
  dependencies: blueprints,
)

python = import('python')

conf = configuration_data()
conf.set('PYTHON', python.find_installation('python3').full_path())
conf.set('VERSION', meson.project_version())
conf.set('localedir', get_option('prefix') / get_option('localedir'))
conf.set('pkgdatadir', pkgdatadir)

configure_file(
  input: 'nucleus.in',
  output: 'nucleus',
  configuration: conf,
  install: true,
  install_dir: get_option('bindir'),
  install_mode: 'r-xr-xr-x'
)

nucleus_sources = [
  '__init__.py',
  'periodic_table_data.py',
  'main.py',
  'window.py',
  'ui/grid_card.py',
  'ui/element_info.py',
  'ui/electron_shell_dialog.py',
  'utils.py',
]

install_data(nucleus_sources, install_dir: moduledir)
