# EPSLab

Optimization tools implementation on an electrical power system. Support `cplex`, `osqp`, and `miosqp` solver.

## Installation

### Install Python

1. EPSLab support Python 3.8.x to 3.10.x, but we recommend using Python 3.10.11 which can be downloaded from [here](https://www.python.org/downloads/release/python-31011/).

1. Check if you already have Python before running the Python installer. You can check if any Python is already installed or not by calling Python from a terminal or command prompt.

   ```shell
   py
   ```

   > **Note**
   >
   > * Try to find the command to launch Python on your device
   > * The command to launch Python might not be `py`, but `python` or `python3`
   > * That command will be used to install cplex
   > * If your device contains multiple python versions, read [here](guide/README_PYTHON_ENVIRONMENT.md)

### Install IDE

We recommend to install [VSCode](https://code.visualstudio.com/download) and [Jupyter Notebook](https://jupyter.org/install#jupyter-notebook). Then, you can use Jupyter Notebook inside VSCode. For more information regarding running Jupyter Notebook inside VSCode, see [here](https://code.visualstudio.com/docs/datascience/jupyter-notebooks).

### Install `EPSLab`

1. Download the whole repository of [EPSLab](https://github.com/UGM-EPSLab/EPSLab) or clone (require SSH) using Command Prompt:

   ```bash
   git clone git@github.com:UGM-EPSLab/EPSLab.git
   ```

   > **Note**
   >
   > * We recommend user to use SSH for an easier ESPLab updates and contributing back. Learn more about setting up your SSH [here](guide/README_SSH.md)

1. Open `EPSLab/` directory and run `pip install -e .` via command prompt. The most recommended way is to include all extras except cplex using `pip install -e .[all-no-cplex]`. For macOS, try using `pip install -e '.[all-no-cplex]'` to fix `zsh: no matches found:`.

   ```bash
   cd /PATH/TO/EPSLab
   pip install -e .[all-no-cplex]
   ```

   > **Note**
   >
   > If you got error unrecognized command for `pip`, try replacing `pip` with `py -m pip` instead.

   <!-- For experimentation that did not relied on `cplex`, you can bypass python-require using `pip install .[all-no-cplex] --ignore-requires-python`` -->

### Install CPLEX

To install `cplex`, you can choose between downloading the [student version via IBM Data Science](#student-version-via-ibm-data-science) or the [student version mirror file via GitHub](#student-version-mirror-file-via-github).

> **Note**
>
> * Make sure that no cplex community version is installed before installing the student version by running `pip uninstall cplex`.
> * Using ILOG to install cplex make it able to install on various Python version.
> * Current EPSLab development focus on Python 3.10, but other Python version is still supported.

#### Student Version via IBM Data Science

1. Go to [IBM Data Science](https://www.ibm.com/academic/topic/data-science)

1. Navigate to `Software > ILOG > Download`.

1. Enter ILOG V22.10 part number `G0798ML` (or use text-based search). Choose the HTTP download method (do not use download director). Search.

1. Click the check box for the product for your OS. Scroll down. Select I agree. Click Download now.

1. Install ILOG 22.

   Ubuntu:

   ```bash
   chmod +x ILOG_COS_22.10_LINUX_X86_64.bin 
   sudo ./ILOG_COS_22.10_LINUX_X86_64.bin
   ```

   Windows:

   Run `ILOG_CPLEX_OS_22.10_WIN_X86_64.exe`.

1. Find the location of cplex `setup.py` and install it.

   ```bash
   pip install . install
   ```

   On Ubuntu, the location of ILOG `setup.py` is likely to be in `cd /opt/ibm/ILOG/CPLEX_Studio221/cplex/python/3.10/x86-64_linux`.
   On Windows, the location of ILOG `setup.py` is likely to be in `cd "C:\Program Files\IBM\ILOG\CPLEX_Studio221\cplex\python\3.10\x64_win64"`

   > **Note**
   >
   > * If you get error `could not create 'cplex.egg-info': Access is denied`, copy all files in `x64_win64` to other folder outside `C:\Program Files` and retry installation from that folder.

#### Student Version Mirror File via GitHub

1. Download or clone [cplex mirror](https://github.com/UGM-EPSLab/cplex) in EPSLab GitHub organization.

   ```bash
   git clone git@github.com:UGM-EPSLab/EPSLab.git
   ```

1. Navigate to `cplex-22.1` (or your preferred version).

   Ubuntu:

   ```bash
   cd ../cplex/cplex-22.1/linux/3.10/x86-64_linux
   ```

   Windows:

   ```bash
   cd ../cplex/cplex-22.1/windows/3.10/x64_win64
   ```

   Mac:

   ```bash
   cd ../cplex/cplex-22.1.1/mac/3.10/arm64_osx
   ```

1. Install `cplex-22.1` (or your preferred version):

   ```bash
   pip install . install
   ```

## Usage

### Run EPSLab

EPSLab requires all files and only those files in a single folder as the input. See `data/` for data examples and `notebooks/` for IPython notebook examples used by `epslab`.

> **Note**
>
> * We recommend you to explore the provided examples in `notebooks/` before doing anything else. Alternatively, the plain Python version of those notebooks also available in `scripts/`.

### Choosing constraints

All available constraints can be seen in `example/example.py`, in `constraints`.

### Choosing Data File

1. Prepare your data file (chose between `.xlsx` or `.csv`, `.xls` is not supported anymore).

1. Data must follow one of the templates available in `data/`.

1. Copy your data file to a folder.

1. Enter the `PATH_TO_DATA_FOLDER` in `.load_data(path_data=PATH_TO_DATA_FOLDER)`.

### Choosing Solver

1. You can specify the solver when calling `.solve`. If no solver is specified, `cplex` solver will be used as default:

   ```python
   theCase.solve(solver='cplex')
   ```

### Results

1. Here is the list of interesting outputs after running a simulation:

   ```python
   theCase.solver_object  # containing problem formulation based on solver_name
   theCase.solver_solution  # containing solution based on solver_name
   theCase.summary  # storing value extracted and processed from solver_solution
   ```

1. Your result will be automatically saved with folder naming based on `input_folder_name`

1. To avoid replacing the previous result, make sure to change the name of your input folder

### Data Manual

1. The number of states must be consistent in everything (`bus_data`, `sun`, `load_data`, etx)

1. The number of states is referred to the number of rows in `loadData`

1. In `bus_load`, `bus_sun`, and `bus_wind` the columns are in `(s,t)`:

   ```plaintext
   s1t1, s1t2, ..., s2t1, s2t2,...
   ```

### Editing Data in Code

You can replace data from `.inputDataPath(PATH_TO_DATA_FOLDER)` using
`.inputData(data_name, data_value)` and vice versa.

```python
# initiate
theCase = UnitCommitment() # inherit the class
data_name = 'load_data' # the name of the data, must follow template
data_value = [150,150,150] # data type can be list, numpy, and pd.DataFrame
theCase.input_data_array(data_name, data_value)
```

Directly changing `theCase` value is also accepted before running `theCase.make_matrices()`. After that, `theCase` unit commitment matrix problem is already built. Directly changing the value of the matrix is also possible before running `.solve()`.

### Adding Your Own Unit Commitment Problems

1. Outside `epslab/unit_commitment.py`:

   * Add or edit `.csv` or `.xlsx` file in `data/`

   * Add the index of your new column to `epslab/constants/index_unit_commitment.py`

   * Add your `constraints_name` in your `.py` or `.ipynb` file, see `notebook/example_unit_commitment.py`

1. At `epslab/unit_commitment.py`:

   * Define your decision variable in `# Set Variable #`

   * Define your constraints equation in `# Set Matrices #`

1. At `epslab/meta_class.py`:

   * Modify `# EXPORT METHODS` to export your result

## Contributing

We have some rules and setting to ensure readability. Thus, you can use the optional guide to contribute to EPSLab in [CONTRIBUTING](guide/CONTRIBUTING.md). All of that is fully optional, so don't hesitate to contribute. The maintainer will later format all the codes for you.

## Authors

* **Muhammad Yasirroni** - [yasirroni](https://github.com/yasirroni)

## Acknowledgment

1. [Universitas Gadjah Mada](https://www.ugm.ac.id/)
1. [IBM](https://www.ibm.com/)
1. [Ir. Sarjiya, S.T., M.Eng., Ph.D., IPU](https://www.researchgate.net/profile/Sarjiya_Sarjiya)
