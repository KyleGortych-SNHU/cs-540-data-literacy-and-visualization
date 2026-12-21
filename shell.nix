{
  pkgs ? import <nixpkgs> { },
}:

let
  python = pkgs.python312;

  extras = [
    "jupyterlab"
    "ipykernel"
    "ipywidgets"
    "setuptools<81"
  ];

in
pkgs.mkShell {
  packages = [
    python
    pkgs.uv
  ];

  env = {
    UV_PYTHON_DOWNLOADS = "never";

    LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
      pkgs.stdenv.cc.cc.lib
      pkgs.zlib
    ];
  };

  shellHook = ''
    jupyter() {
      uv run \
        --no-project \
        --python ${python}/bin/python3 \
        --with-requirements requirements.txt \
        ${pkgs.lib.concatMapStringsSep " " (p: "--with '${p}'") extras} \
        -- jupyter "$@"
    }
    
    pytest() {
      uv run \
        --no-project \
        --python ${python}/bin/python3 \
        --with-requirements requirements.txt \
        --with-requirements ../../requirements-test.txt \
        -- pytest "$@"
    }
  '';
}
